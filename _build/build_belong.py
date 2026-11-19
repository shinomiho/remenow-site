import re
# -*- coding: utf-8 -*-
"""be-long の LP（https://remenow.tokyo/belong/）を作る。2026-11-15 作成。

- 文言の原本は、森さんが仕上げた第11版フライヤー（2026-10-15 社長「このまま社外に渡してよい」）と、
  それに合わせたオルタナ紹介ページの画面案 ~/remenow-docs/belong/site-175382/web-mock.html。
  森さんの直した言い回しは読みやすさを理由に変えない。
- 表記のきまり（belong-shiryo）：オルタナ＝「監修・販売」／リミー＝「開発・運営」、住所は区付き、
  6因子は必ず「6因子［3Ps+WAT］」、文中の be-long はロゴ画像、窓口は be-long事務局 csr@alterna.co.jp。
  「日本初」「UWESを搭載」は書かない。値段は載せない（個別相談で）。
- be-long はオルタナの商標なので、会社サイトの「事業」には並べない（メニュー・切り替えバーに入れない）。
  会社概要・/reme/・最新情報・フッターの定着診断の列からたどれるようにする。
- 説明会の告知は EVENT。終わった時刻を過ぎると JS で自動で「次回は決まり次第」に切り替わる。
  次の回が決まったら EVENT を書き換えて再生成する。
- 画面写真は ~/contents/reme/20260914_belong-ui-catalog/shots/（因子名が新しい版）から切り出す。
  旧い因子名（自己調整感）が写っている写真は使わない。

実行: python3 _build/build_belong.py
"""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pages import GA, canon

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'belong')
IMG = os.path.join(OUT, 'img')
SHOTS = os.path.expanduser('~/contents/reme/20260914_belong-ui-catalog/shots')
FLYER = os.path.expanduser('~/remenow-docs/belong/site-175382/wp/uploads')

MAIL = 'csr@alterna.co.jp'
MAILTO = f'mailto:{MAIL}?subject=be-long%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6%EF%BC%88%E5%80%8B%E5%88%A5%E7%9B%B8%E8%AB%87%EF%BC%89'  # 件名「be-longについて（個別相談）」

# 説明会（終わったら JS で隠れる。次が決まったらここを直す。None なら最初から「決まり次第」）
EVENT = dict(
    title='be-long オンライン説明会（第2回）',
    when='2026年11月24日（火）12:00〜12:45',
    where='オンライン（Zoom）・参加無料',
    host='主催：株式会社オルタナ',
    speakers='登壇：森 摂（株式会社オルタナ 代表取締役社長）／四戸 美穂（株式会社リミー 代表取締役）',
    url='https://peatix.com/event/5235830',
    ends='2026-11-24T12:45:00+09:00',
)

TITLE = 'be-long（ビロング）｜人的資本経営、開示の前に計測を'
DESC = ('企業の人的資本可視化サーベイ「be-long」。全従業員を6因子［3Ps+WAT］・30問（約10分）で計測し、'
        '最短90日ごとの再計測で施策の効果を追います。監修・販売：株式会社オルタナ／開発・運営：株式会社リミー。')

# 6因子［3Ps+WAT］（色は be-long ロゴの6色）
FACTORS = [
    ('❶', 'Purpose', 'パーパスの理解度', '#BF0000', 'P'),
    ('❷', 'Workload', '業務負荷', '#C99A00', 'W'),
    ('❸', 'Adaptability', '業務適応力', '#08AF53', 'W'),
    ('❹', 'Psychological Safety', '心理的安全性', '#1E4E79', 'P'),
    ('❺', 'Team Sharing', '組織との共有度', '#7030A0', 'W'),
    ('❻', 'Personal Transformation', '行動変容', '#7E6004', 'P'),
]

LOGO = '<img class="blg" src="../assets/logo_belong.png" alt="be-long">'


def prep_images():
    """画面写真を切り出し、フライヤーを写す（すでにあれば作り直さない）"""
    from PIL import Image
    os.makedirs(IMG, exist_ok=True)
    crops = {  # 出力名: (元, 切り出し範囲 1920x1080 基準)
        # 製品のレーダーは日本語の因子名なので使わない（2026-11-15 社長「レーダーの表記が 3Ps+WAT になっていない」）。
        # 本人向けは radar_svg() の図、管理者向けは「今の状態／次の2週間」の部分だけ切り出す。
        'shot-manager-advice.jpg': ('c-06-manager-advice.png', (640, 760, 1280, 1060)),
        'shot-dashboard.jpg': ('b-01-summary.png', (420, 0, 1500, 1080)),
    }
    for out, (src, box) in crops.items():
        dst = os.path.join(IMG, out)
        if os.path.exists(dst):
            continue
        im = Image.open(os.path.join(SHOTS, src)).convert('RGB').crop(box)
        im.thumbnail((900, 1200))
        im.save(dst, quality=84, optimize=True)
    for src, out in [('be-long_flyer_v11_front.jpg', 'flyer-front.jpg'),
                     ('be-long_flyer_v11_back.jpg', 'flyer-back.jpg'),
                     ('be-long_flyer_v11.pdf', 'be-long_flyer.pdf')]:
        dst = os.path.join(IMG if out.endswith('.jpg') else OUT, out)
        if not os.path.exists(dst):
            shutil.copyfile(os.path.join(FLYER, src), dst)


def radar_svg(w=420):
    """6因子［3Ps+WAT］のレーダー（フライヤーと同じ並び・目盛り1〜5の六角形・線は緑1色、前回は点線）。数値は見本"""
    import math
    cx, cy, R = 210, 200, 120
    now = [3.2, 3.1, 3.4, 3.9, 3.7, 3.3]
    prev = [2.9, 2.7, 3.3, 3.8, 3.5, 3.0]
    lab = [('❶Purpose', 'パーパスの理解度'), ('❷Workload', '業務負荷'), ('❸Adaptability', '業務適応力'),
           ('❹Psychological Safety', '心理的安全性'), ('❺Team Sharing', '組織との共有度'), ('❻Personal Transformation', '行動変容')]
    col = [f[3] for f in FACTORS]
    def pt(i, r):
        a = -math.pi / 2 + i * math.pi / 3
        return cx + r * math.cos(a), cy + r * math.sin(a)
    poly = lambda vals: ' '.join('%.1f,%.1f' % pt(i, R * v / 5) for i, v in enumerate(vals))
    rings = ''.join(f'<polygon points="{poly([k]*6)}" fill="none" stroke="#d5e2dd" stroke-width="1"/>' for k in range(1, 6))
    spokes = ''.join('<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="#d5e2dd"/>' % ((cx, cy) + pt(i, R)) for i in range(6))
    anchors = ['middle', 'start', 'start', 'middle', 'end', 'end']
    labels = ''
    for i, ((en, ja), anc) in enumerate(zip(lab, anchors)):
        x, y = pt(i, R + 18)
        dy = -14 if i == 0 else (16 if i == 3 else 0)
        labels += (f'<text x="{x:.1f}" y="{y + dy:.1f}" text-anchor="{anc}" font-size="13" font-weight="700" fill="{col[i]}">{en}</text>'
                   f'<text x="{x:.1f}" y="{y + dy + 15:.1f}" text-anchor="{anc}" font-size="11.5" fill="#5b6762">{ja}</text>')
    return f'''<svg viewBox="-112 0 556 420" width="{w}" role="img" aria-label="6因子［3Ps+WAT］のレーダーチャート（見本）：今回と前回">
<rect x="-112" width="556" height="420" fill="#fff"/>{rings}{spokes}
<polygon points="{poly(prev)}" fill="none" stroke="#7a8a84" stroke-width="2" stroke-dasharray="5 4"/>
<polygon points="{poly(now)}" fill="rgba(15,107,87,.15)" stroke="#0F6B57" stroke-width="3"/>
{''.join('<circle cx="%.1f" cy="%.1f" r="4" fill="#0F6B57"/>' % pt(i, R * v / 5) for i, v in enumerate(now))}
<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-size="12" font-weight="700" fill="#0F6B57" opacity=".55">6因子［3Ps+WAT］</text>
{labels}
<g font-size="12" fill="#5b6762"><line x1="120" y1="400" x2="146" y2="400" stroke="#7a8a84" stroke-width="2" stroke-dasharray="5 4"/><text x="152" y="404">前回</text><line x1="220" y1="400" x2="246" y2="400" stroke="#0F6B57" stroke-width="3"/><text x="252" y="404">今回</text></g>
</svg>'''


FAQ_EXTRA = [
    ('社員や人事の手間はどのくらいですか', '社員は30問・約10分の回答だけです。計測の時期になると、本人専用の回答リンクがメールで自動で届き、終了の3日前には未回答の方へ自動で再送します。'),
    ('いまのエンゲージメント調査と一緒に使えますか', '使えます。置き換えるものではありません。年1回の調査で全社の状態を見て、be-long で最短90日ごとに繰り返し測り、上司と本人の1on1から次の一手まで回す、という組み合わせができます。'),
    ('有価証券報告書で、この5つのスコアの開示は決められていますか', '決められていません。有価証券報告書で数値の記載が求められているのは、女性管理職比率・男性の育児休業取得率・男女の賃金の差異などです（別途の集計が必要です）。be-long のスコアは、人材育成方針・社内環境整備方針の「指標と目標」に、貴社が自社の指標として選んで使える数字です。開示する内容の最終判断は貴社で行ってください。'),
]


def faq_html():
    """よくある質問。原本は Google ドキュメント「be-long_Q&A集」（画面イメージ集キットの qa.json を _build/belong_qa.json に写したもの）。
    文言はドキュメントの原文どおり。直すならドキュメント側。LP だけの項目（設問の例など）は FAQ_EXTRA。"""
    import html as _h, json as _j
    def inline(t):
        t = _h.escape(t)
        t = re.sub(r'\[([^\]]+)\]\((mailto:[^)]+)\)', r'<a href="\2">\1</a>', t)
        return t.replace('be-long', LOGO)
    qa = _j.load(open(os.path.join(os.path.dirname(__file__), 'belong_qa.json'), encoding='utf-8'))
    out = ''
    for sec in qa['sections']:
        out += f'<h3 class="faq-h">{inline(sec["title"])}</h3><div class="faq">'
        for it in sec['items']:
            body, ul = '', []
            for b in it['a']:
                if 'li' in b: ul.append(f'<li>{inline(b["li"])}</li>'); continue
                if ul: body += '<ul>' + ''.join(ul) + '</ul>'; ul = []
                body += f'<p>{inline(b["p"])}</p>'
            if ul: body += '<ul>' + ''.join(ul) + '</ul>'
            out += f'<details><summary>{inline(it["q"])}</summary><div class="fa">{body}</div></details>'
            if it['q'].startswith('回答にかかる時間'):
                out += FAQ_SAMPLE
        out += '</div>'
    out += '<h3 class="faq-h">そのほか</h3><div class="faq">' + ''.join(
        f'<details><summary>{q.replace("be-long", LOGO)}</summary><div class="fa"><p>{a.replace("be-long", LOGO)}</p></div></details>' for q, a in FAQ_EXTRA) + '</div>'
    return out


FAQ_SAMPLE = ('<details><summary>どんな設問ですか。例を見せてください。</summary><div class="fa">'
    '<p>どれも「いまの自分にどのくらい当てはまるか」を5段階で答えます。正解・不正解はありません。30問のうち5問の例です。</p>'
    '<ol class="qs">'
    '<li><span class="f" style="--c:#C99A00">❷ 業務負荷</span>業務量は自分にとって適切だと感じる</li>'
    '<li><span class="f" style="--c:#08AF53">❸ 業務適応力</span>今日の業務内容は理解できていると感じる</li>'
    '<li><span class="f" style="--c:#7030A0">❺ 組織との共有度</span>困ったときに相談できる人がいる</li>'
    '<li><span class="f" style="--c:#1E4E79">❹ 心理的安全性</span>上司に気軽に質問できる</li>'
    '<li><span class="f" style="--c:#BF0000">❶ パーパスの理解度</span>仕事に対して前向きな気持ちを持てている</li></ol>'
    '<div class="scale"><span>全く当てはまらない</span><span>あまり当てはまらない</span><span>どちらともいえない</span><span>やや当てはまる</span><span>非常に当てはまる</span></div>'
    '<p><b>どう答えても、本人に不利なことは起きません。</b>結果を人事評価・処遇・解雇・懲戒の判断に使うことはありません。1問1問の回答内容は社内の誰も見ず、本人と直属の上長に返るのは6因子に集計した結果だけです。回答の前に、本人の画面でもこの約束を示し、同意をいただいてから始めます。</p>'
    '</div></details>')


def factor_fig():
    def chip(f):
        n, en, ja, col, _ = f
        return f'<li style="--c:{col}"><span class="n">{n}</span><b>{en}</b><span class="ja">{ja}</span></li>'
    ps = ''.join(chip(f) for f in FACTORS if f[4] == 'P')
    wat = ''.join(chip(f) for f in FACTORS if f[4] == 'W')
    return f'''<div class="ffig" role="figure" aria-label="6因子モデル［3Ps+WAT］">
  <div class="fgrp"><div class="fh"><b>3Ps</b><span>3つのP</span></div><ul>{ps}</ul></div>
  <div class="fplus" aria-hidden="true">＋</div>
  <div class="fgrp"><div class="fh"><b>WAT</b><span>W・A・T</span></div><ul>{wat}</ul></div>
</div>'''


ITO_VIEWS = [
    ('経営戦略と人材戦略の連動', '6因子［3Ps+WAT］の推移を、人材戦略が経営戦略どおりに進んでいるかを見る数字として、経営会議で使えます'),
    ('As is–To be ギャップの定量把握', '6因子［3Ps+WAT］・30問を同じものさしで測り、今の状態と前回からの差を数字で出します'),
    ('企業文化への定着', 'パーパスの理解度と行動の変化を、最短90日ごとに同じものさしで追えます'),
]
ITO_FACTORS = [  # (名前, 説明, 強い連関か)
    ('動的な人材ポートフォリオ', '異動・配置転換のあと、業務適応力と業務負荷がどう動いたかを追えます', True),
    ('知・経験のD&amp;I', '心理的安全性と組織との共有度を属性別に（一定人数以上の区分のみ）', True),
    ('リスキル・学び直し', '学びのあと、行動変容の因子が動いたかを数字で確かめられます', False),
    ('社員エンゲージメント', '6因子［3Ps+WAT］のスコアを、一人ひとり・最短90日ごとに測ります', True),
    ('時間や場所にとらわれない働き方', '在宅と出社で、組織との共有度や業務負荷に差が出ていないかを見られます', False),
]


def ito():
    v = ''.join(f'<li class="st"><span class="no">{i}</span><div><b>{t}</b><p>{d}</p></div></li>' for i, (t, d) in enumerate(ITO_VIEWS, 1))
    f = ''.join(f'<li class="{"st" if s else "wk"}"><span class="no">{i}</span><div><b>{t}</b><p>{d}</p></div></li>' for i, (t, d, s) in enumerate(ITO_FACTORS, 1))
    return f'''<div class="ito">
  <div><h3>3つの視点（Perspectives）</h3><ol>{v}</ol></div>
  <div><h3>5つの共通要素（Factors）<span class="lg"><i class="st"></i>強い連関 <i class="wk"></i>弱い連関</span></h3><ol>{f}</ol></div>
</div>'''


def event_block():
    later = '<p class="ev-later">次回の説明会の日程は、決まり次第このページでお知らせします。それまでは、個別相談（無料・30分）で同じ内容をご説明します。</p>'
    if not EVENT:
        return f'<div class="event">{later}</div>'
    e = EVENT
    return f'''<div class="event" data-ends="{e['ends']}">
  <div class="ev-now">
    <div class="ev-tag">説明会</div>
    <h3>{e['title'].replace('be-long', LOGO)}</h3>
    <dl><dt>日時</dt><dd>{e['when']}</dd><dt>会場</dt><dd>{e['where']}</dd><dt>主催</dt><dd>{e['host'].replace('主催：','')}</dd><dt>登壇</dt><dd>{e['speakers'].replace('登壇：','')}</dd></dl>
    <p>6因子［3Ps+WAT］で組織の状態を計測し、最短90日ごとの再計測で施策の効果を追う仕組みについて、設計の考え方・運用のイメージ・導入までの進め方と予算をご説明します。</p>
    <a class="btn" href="{e['url']}" target="_blank" rel="noopener">Peatix でお申し込み（無料）</a>
  </div>
  <div class="ev-after" hidden>{later}</div>
</div>'''


CSS = '''
:root{--g:#0F6B57;--g2:#E6F2EE;--g3:#B9DDD0;--ink:#1d2421;--mut:#5b6762;--line:#dfe6e3;--bg:#fff;--soft:#F5F8F7;--red:#BF0000;--navy:#1E4E79}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"BIZ UDPGothic","Hiragino Sans","Noto Sans JP",sans-serif;font-size:16.5px;line-height:1.85;-webkit-text-size-adjust:100%}
img{max-width:100%;height:auto}
a{color:var(--g)}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
.narrow{max-width:820px}
.blg{height:1.08em;width:auto;vertical-align:-.16em;margin:0 .08em}
.top{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:50}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:58px;gap:12px}
.top .brand img{height:30px;display:block}
.top nav{display:flex;gap:18px;align-items:center;font-size:14px}
.top nav a{color:var(--ink);text-decoration:none}
.top nav a.cta{background:var(--g);color:#fff;padding:7px 16px;border-radius:999px;font-weight:700}
@media(max-width:760px){.top nav a:not(.cta){display:none}}
.btn{display:inline-block;background:var(--g);color:#fff;text-decoration:none;font-weight:700;padding:14px 26px;border-radius:999px;font-size:16px;line-height:1.4}
.btn:hover{filter:brightness(1.1)}
.btn.ghost{background:#fff;color:var(--g);box-shadow:inset 0 0 0 2px var(--g)}
.hero{background:linear-gradient(180deg,#fff 0%,var(--g2) 100%);padding:52px 0 60px}
.hero .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:44px;align-items:center}
.hero .kicker{font-size:12.5px;letter-spacing:.14em;color:var(--mut);margin:0 0 6px}
.hero .lg{height:60px;width:auto;display:block;margin-bottom:18px}
.hero h1{font-size:clamp(30px,4.6vw,48px);line-height:1.3;margin:0 0 14px;letter-spacing:.01em}
.hero h1 .r{color:var(--red)}.hero h1 .b{color:var(--navy)}
.hero .sub{font-size:18px;margin:0 0 22px;color:var(--ink)}
.stats{display:flex;gap:12px;margin:0 0 26px;flex-wrap:wrap}
.stats div{border:3px solid var(--c);border-radius:10px;padding:6px 14px;text-align:center;background:#fff;min-width:104px}
.stats b{display:block;font-size:30px;line-height:1.15;color:var(--c)}
.stats span{font-size:12.5px;color:var(--mut)}
.hero .ctas{display:flex;gap:12px;flex-wrap:wrap}
.hero .by{display:flex;gap:22px;align-items:center;margin-top:26px;font-size:12px;color:var(--mut);flex-wrap:wrap}
.hero .by span{display:flex;align-items:center;gap:8px}
.hero .by img{height:22px;width:auto}
.hero .by img.reme{height:30px}
.hero .shot{background:#fff;border-radius:14px;box-shadow:0 18px 40px rgba(15,107,87,.18);padding:10px;position:relative}
.hero .shot img{display:block;border-radius:8px}
.hero .shot figcaption{font-size:12px;color:var(--mut);text-align:center;margin-top:6px}
@media(max-width:860px){.hero .wrap{grid-template-columns:1fr}.hero{padding:34px 0 40px}.hero .lg{height:46px}}
section{padding:64px 0}
section.soft{background:var(--soft)}
.eyebrow{font-size:12.5px;letter-spacing:.16em;color:var(--g);font-weight:700;margin:0 0 6px}
h2{font-size:clamp(23px,3vw,30px);line-height:1.45;margin:0 0 20px;padding-left:14px;border-left:6px solid var(--g)}
h3{font-size:18px;margin:0 0 10px}
p{margin:0 0 14px}
.lead{font-size:17.5px}
.note{font-size:13px;color:var(--mut)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:36px;align-items:start}
@media(max-width:820px){.two{grid-template-columns:1fr}}
.name{display:flex;gap:24px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:22px 26px}
.name img{height:56px;width:auto;flex:none}
@media(max-width:600px){.name{flex-direction:column;align-items:flex-start}}
.ffig{display:flex;gap:16px;align-items:stretch;margin:22px 0}
.fgrp{flex:1;background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px}
.fh{display:flex;align-items:baseline;gap:10px;margin-bottom:10px}
.fh b{font-size:24px;color:var(--g)}.fh span{font-size:13px;color:var(--mut)}
.fgrp ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.fgrp li{border-left:6px solid var(--c);background:var(--soft);border-radius:6px;padding:8px 12px;display:grid;grid-template-columns:auto 1fr;column-gap:8px;line-height:1.45}
.fgrp li .n{grid-row:span 2;color:var(--c);font-size:20px}
.fgrp li b{font-size:15.5px}.fgrp li .ja{font-size:13.5px;color:var(--mut)}
.fplus{display:flex;align-items:center;font-size:28px;color:var(--g);font-weight:700}
@media(max-width:700px){.ffig{flex-direction:column}.fplus{justify-content:center}}
.fradar{margin:18px 0 0;background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.fradar>div{max-width:420px;margin:0 auto}.fradar svg{width:100%;height:auto;display:block}
.fradar figcaption{font-size:13.5px;color:var(--mut);line-height:1.7;margin-top:4px}
.steps{list-style:none;counter-reset:st;margin:20px 0;padding:0;display:grid;gap:12px}
.steps li{counter-increment:st;position:relative;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 18px 14px 64px}
.steps li::before{content:counter(st);position:absolute;left:16px;top:14px;width:34px;height:34px;border-radius:50%;background:var(--g);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.steps b{font-size:16.5px}.steps p{margin:4px 0 0;font-size:15px;line-height:1.7}
.loginfaq{background:var(--g2);border-radius:12px;padding:14px 18px}
.loginfaq p{margin:6px 0;font-size:15px}
.out.o3{border:2px solid var(--g)}
.kpi-link{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.kpi-link span{grid-column:3;justify-self:center;position:relative;font-size:13px;font-weight:700;color:var(--g);padding:22px 0 6px}
.kpi-link span::before{content:"";position:absolute;left:50%;top:0;height:20px;border-left:2px dashed var(--g)}
@media(max-width:900px){.kpi-link{display:block;text-align:center}}
.kpis{margin-top:0;background:#fff;border:2px solid var(--g);border-radius:14px;padding:22px 24px}
.kpis .n3{display:inline-flex;align-items:center;justify-content:center;background:var(--g);color:#fff;border-radius:50%;width:28px;height:28px;font-size:15px;margin-right:8px;vertical-align:2px}
.kpis h3{font-size:20px}.kpi-tag{display:inline-block;background:var(--g);color:#fff;font-size:12.5px;font-weight:700;border-radius:999px;padding:2px 12px;margin:0 0 8px}
.kpis ul{list-style:none;margin:16px 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}
.kpis li{background:var(--soft);border-radius:10px;padding:12px 14px;display:flex;flex-direction:column;gap:4px}
.kpis li b{font-size:16px;color:var(--g)}.kpis .d{font-size:14.5px;line-height:1.65}.kpis .m{font-size:12.5px;color:var(--mut);margin-top:auto}
.kpishot{margin:16px 0 4px}.kpiscroll{overflow-x:auto;-webkit-overflow-scrolling:touch}.swipe{display:none;font-size:12px;color:var(--g);text-align:center;margin:4px 0 0}@media(max-width:760px){.kpishot .kpiscroll img{width:760px;max-width:none}.swipe{display:block}}.kpishot img{width:100%;height:auto;display:block;border:1px solid var(--line);border-radius:10px}.kpishot figcaption{font-size:12.5px;color:var(--mut);margin-top:6px;text-align:center}
.kpi-more{font-size:15px;margin:0 0 6px}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:20px 0 14px}
.facts div{background:var(--soft);border-top:4px solid var(--g);border-radius:10px;padding:12px 14px}
.facts b{display:block;font-size:30px;color:var(--g);line-height:1.2}.facts b small{font-size:16px}
.facts span{font-size:13.5px;line-height:1.55;display:block;margin-top:4px}
@media(max-width:760px){.facts{grid-template-columns:1fr 1fr}}
.faq-h{font-size:16px;color:var(--g);margin:26px 0 8px}.faq .fa ul{margin:4px 0 8px;padding-left:1.3em}.faq .fa li{margin:2px 0}
.qs{margin:8px 0;padding-left:1.4em}.fa .scale{margin-bottom:14px}
.qs-h{font-weight:700;color:var(--g);margin:0 0 8px}
.qs ol{margin:0;padding-left:1.4em}.qs li{padding:7px 0;border-bottom:1px dashed var(--line);font-size:16px}
.qs li:last-child{border-bottom:0}
.qs .f{display:inline-block;font-size:12px;font-weight:700;color:var(--c);border:1px solid var(--c);border-radius:999px;padding:0 8px;margin-right:10px;vertical-align:1px;white-space:nowrap}
.scale{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-top:12px}
.scale span{background:var(--soft);border:1px solid var(--line);border-radius:8px;font-size:12.5px;text-align:center;padding:6px 4px;line-height:1.4}
@media(max-width:600px){.scale{grid-template-columns:1fr}.qs .f{display:block;width:max-content;margin:0 0 2px}}
.safe{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:10px}
.safe div{background:var(--g2);border-radius:12px;padding:14px 16px}
.safe b{color:var(--g);font-size:16px}.safe b::before{content:"✓ "}.safe p{margin:4px 0 0;font-size:14.5px;line-height:1.7}
@media(max-width:700px){.safe{grid-template-columns:1fr}}
.safe-msg{text-align:center;font-weight:700;color:var(--g);font-size:17px;margin:20px 0 6px}
.chain{list-style:none;margin:26px 0 8px;padding:0;display:grid;grid-template-columns:repeat(6,1fr);gap:18px}
.chain li{word-break:keep-all;position:relative;background:#fff;border:2px solid var(--g3);border-radius:12px;padding:16px 10px;font-weight:700;font-size:15px;line-height:1.5;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:92px}
.chain li:not(:last-child)::after{content:"➜";position:absolute;right:-16px;top:50%;transform:translateY(-50%);color:var(--g);font-size:14px}
.chain li.top{background:var(--g);border-color:var(--g);color:#fff}
.chain li.end{background:var(--g2);border-color:var(--g)}
.chain .tag{display:inline-flex;align-items:center;gap:2px;background:#fff;color:var(--g);border-radius:999px;padding:1px 8px;font-size:11.5px;margin-bottom:6px;white-space:nowrap}
.chain .tag .blg{height:1.2em}
.chain-msg{word-break:keep-all;text-align:center;font-size:clamp(18px,2.4vw,22px);font-weight:700;color:var(--g);margin:26px 0 0;line-height:1.6}
@media(max-width:900px){.chain{grid-template-columns:1fr;gap:22px;max-width:420px;margin-left:auto;margin-right:auto}.chain li{min-height:0;padding:12px}.chain li:not(:last-child)::after{right:auto;left:50%;top:auto;bottom:-21px;transform:translateX(-50%) rotate(90deg)}}
.pd-start{background:var(--g2);border-radius:10px;padding:12px 16px;margin:22px 0 14px;font-size:15px}
.pd-start b{color:var(--g);margin-right:10px}
.pdca{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.pdca li{background:#fff;border:2px solid var(--pc,var(--g));border-radius:12px;padding:16px;display:flex;gap:12px;position:relative}
.pdca li:not(:last-child)::after{content:"➜";position:absolute;right:-13px;top:28px;color:var(--g);font-size:14px;background:var(--bg);line-height:1}
.pdca i{font-style:normal;flex:none;width:34px;height:34px;border-radius:50%;background:var(--pc,var(--g));color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:17px}
.pdca em{font-style:normal;font-size:12.5px;font-weight:700;color:var(--pc,var(--g));display:block;letter-spacing:.04em}.pdca b{font-size:16.5px;display:block;line-height:1.45}.pdca .who{display:inline-block;font-size:12px;background:var(--soft);border:1px solid var(--line);border-radius:999px;padding:0 8px;margin:2px 0 6px;color:var(--mut)}
.pdca p{margin:0;font-size:14.5px;line-height:1.7}
.pd-loop{text-align:center;font-weight:700;color:var(--g);margin:14px 0 22px}
.pd-vs{display:grid;grid-template-columns:1fr 1.6fr;gap:14px}
.pd-vs>div{border:1px solid var(--line);border-radius:12px;padding:14px 18px;background:var(--soft)}
.pd-vs>div.b{background:var(--g2);border:2px solid var(--g)}
.pd-vs p{margin:4px 0 0;font-size:15px}.pd-vs strong{color:var(--g)}
@media(max-width:900px){.pdca{grid-template-columns:1fr 1fr}.pdca li::after{display:none}.pd-vs{grid-template-columns:1fr}}
@media(max-width:560px){.pdca{grid-template-columns:1fr}}
.cycle{display:flex;gap:0;margin:24px 0 6px;flex-wrap:wrap}
.anytime{display:flex;align-items:stretch;margin:22px 0 0;border:2px solid var(--g);border-radius:12px;overflow:hidden;background:#fff}
.anytime b{flex:none;width:104px;background:var(--g);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-size:19px;line-height:1.3;padding:10px 6px}
.anytime b small{font-size:12px}
.anytime p{margin:0;padding:12px 16px;font-size:15px;line-height:1.7}
.cycle span{flex:1;min-width:0;text-align:center;background:var(--g);color:#fff;font-weight:700;padding:12px 8px;position:relative;margin-right:14px;border-radius:6px}
.cycle span:not(:last-child)::after{content:"";position:absolute;right:-14px;top:50%;transform:translateY(-50%);border:10px solid transparent;border-left:12px solid var(--g3)}
@media(max-width:600px){.stats{gap:8px}.stats div{flex:1;min-width:0;padding:6px 4px}.stats b{font-size:24px}.stats span{font-size:11px;line-height:1.4;display:block}
.cycle{flex-wrap:nowrap}.cycle span{min-width:0;font-size:13px;padding:10px 2px;margin-right:10px}.cycle span:not(:last-child)::after{right:-10px;border-width:7px;border-left-width:8px}.hero .kicker{font-size:11px}}
.cycle span:nth-child(1){background:#1f4d3f}.cycle span:nth-child(2){background:#d86a1c}.cycle span:nth-child(3){background:#1E4E79}.cycle span:nth-child(4){background:#6f9e86;margin-right:0}
.ito{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin:22px 0}
@media(max-width:820px){.ito{grid-template-columns:1fr}}
.ito h3{font-size:16px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px}
.ito .lg{font-size:12px;font-weight:400;color:var(--mut);display:flex;align-items:center;gap:4px}
.ito .lg i{display:inline-block;width:14px;height:14px;border-radius:3px;margin-left:6px}
.ito ol{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.ito li{display:flex;gap:12px;border-radius:10px;padding:12px 14px;line-height:1.55}
.ito li .no{flex:none;width:28px;height:28px;border-radius:50%;background:#fff;color:var(--g);font-weight:700;display:flex;align-items:center;justify-content:center}
.ito li p{margin:2px 0 0;font-size:13.5px}
.ito .st,.ito i.st{background:var(--g);color:#fff}
.ito .wk,.ito i.wk{background:var(--g3);color:var(--ink)}
.ito li.wk .no{color:#3a7f6c}
table.cmp{width:100%;border-collapse:collapse;background:#fff;font-size:15px;margin:18px 0}
table.cmp th,table.cmp td{border:1px solid var(--line);padding:12px 14px;vertical-align:top;text-align:left}
table.cmp thead th{background:var(--soft);font-size:14px}
table.cmp thead th.b{background:var(--g);color:#fff}
table.cmp thead th.b .blg{background:#fff;border-radius:999px;padding:2px 6px;height:1.4em}
table.cmp tbody th{background:var(--soft);white-space:nowrap;font-size:14px}
table.cmp td.b{background:var(--g2);font-weight:700}
.tablewrap{overflow-x:auto}
@media(max-width:600px){table.cmp{font-size:13.5px}table.cmp th,table.cmp td{padding:9px}table.cmp tbody th{white-space:normal}}
.disc{display:grid;grid-template-columns:1fr auto 1fr;gap:16px;align-items:center;margin:22px 0}
.disc .box{background:#fff;border:2px solid var(--g);border-radius:12px;padding:18px 20px}
.disc .box.r{border-color:var(--line)}
.disc ul{margin:8px 0 0;padding-left:1.2em}
.disc .arw{font-size:15px;color:var(--g);font-weight:700;text-align:center;line-height:1.4}
@media(max-width:760px){.disc{grid-template-columns:1fr}.disc .arw{transform:rotate(90deg)}}
.outs{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:22px}
@media(max-width:900px){.outs{grid-template-columns:1fr}}
.out{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}
.out .ph{background:#eef3f1;height:230px;overflow:hidden;border-bottom:1px solid var(--line)}
.out .ph img{width:100%;display:block}
.out .bd{padding:16px 18px}
.out h3{margin:0 0 2px}.out .s{font-size:13.5px;color:var(--g);font-weight:700;margin:0 0 8px}
.out ul{margin:0;padding-left:1.2em;font-size:14.5px;line-height:1.7}
.out .ph.radar{display:flex;align-items:center;justify-content:center;background:#fff;padding:6px}
.out .ph.radar svg{width:100%;height:100%;max-width:300px}
table.cmp3{min-width:640px;table-layout:fixed}
table.cmp3 thead th:first-child{width:18%}
table.cmp3 tbody th{white-space:normal}
.faq details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:0 18px;margin-top:10px}
.faq summary{cursor:pointer;font-weight:700;padding:14px 26px 14px 0;list-style:none;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"＋";position:absolute;right:0;top:13px;color:var(--g);font-weight:900}
.faq details[open] summary::after{content:"−"}
.faq details p{font-size:15.5px}
.event{background:#fff;border:2px solid var(--g);border-radius:14px;padding:24px 26px}
.ev-tag{display:inline-block;background:var(--red);color:#fff;font-size:12px;font-weight:700;padding:2px 10px;border-radius:4px;margin-bottom:6px}
.event dl{display:grid;grid-template-columns:auto 1fr;gap:4px 16px;margin:10px 0 14px;font-size:15px}
.event dt{color:var(--mut)}.event dd{margin:0}
.ev-later{margin:0}
.recs{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.recs li{background:#fff;border:1px solid var(--line);border-radius:10px;padding:14px 18px 14px 48px;position:relative}
.recs li::before{content:"✓";position:absolute;left:18px;top:13px;color:#fff;background:var(--g);width:20px;height:20px;border-radius:50%;font-size:13px;display:flex;align-items:center;justify-content:center}
.team{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:16px 0}
.team div{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 18px}
.team .role{font-size:12.5px;color:var(--mut);margin:0 0 6px}
.team img{height:26px;width:auto;display:block;margin-bottom:8px}
.team img.reme{height:34px}
@media(max-width:600px){.team{grid-template-columns:1fr}}
.contact{background:var(--g);color:#fff;border-radius:16px;padding:34px 30px;display:grid;grid-template-columns:1.3fr 1fr;gap:26px;align-items:center}
.contact h2{border-color:#fff;color:#fff}
.contact a{color:#fff}
.contact .btn{background:#fff;color:var(--g)}
.contact .mail{font-size:15px;margin-top:10px}
.contact .fly{display:flex;gap:10px}
.contact .fly a{flex:1;background:#fff;border-radius:8px;padding:6px;display:block}
.contact .fly img{display:block;border-radius:4px}
@media(max-width:820px){.contact{grid-template-columns:1fr;padding:26px 20px}}
footer{border-top:1px solid var(--line);padding:26px 0 40px;font-size:13px;color:var(--mut)}
footer .wrap{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
footer a{color:var(--mut);margin-left:14px}
footer a:first-child{margin-left:0}
'''

JS = '''
(function(){document.querySelectorAll('.event[data-ends]').forEach(function(el){
  var end=Date.parse(el.getAttribute('data-ends'));
  if(!isNaN(end)&&Date.now()>end){var a=el.querySelector('.ev-now'),b=el.querySelector('.ev-after');if(a)a.hidden=true;if(b)b.hidden=false;}
});})();
'''


def page():
    stats = ''.join(f'<div style="--c:{c}"><b>{n}</b><span>{s}</span></div>' for n, s, c in
                    [('30<small style="font-size:16px">問</small>', '所要 約10分', 'var(--navy)'),
                     ('90<small style="font-size:16px">日</small>', '最短90日ごとに<br>繰り返し測る', 'var(--g)'),
                     ('6<small style="font-size:16px">因子</small>', '［3Ps+WAT］', 'var(--red)')])
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
{GA}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{canon('belong/')}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon('belong/')}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://remenow.tokyo/belong-release-2026-kv.png">
<meta property="og:site_name" content="リミー">
<meta property="og:locale" content="ja_JP">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="../favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=BIZ+UDPGothic:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="./"><img src="../assets/logo_belong.png" alt="be-long"></a>
  <nav><a href="#why">なぜ今</a><a href="#about">特長</a><a href="#process">仕組み</a><a href="#ito">伊藤レポート</a><a href="#outputs">アウトプット</a><a href="#login">ログイン</a><a href="#faq">よくある質問</a><a href="#event">説明会</a><a class="cta" href="#contact">お問い合わせ</a></nav>
</div></header>

<div class="hero"><div class="wrap">
  <div>
    <p class="kicker">HUMAN CAPITAL MANAGEMENT PLATFORM</p>
    <img class="lg" src="../assets/logo_belong.png" alt="be-long（ビロング）">
    <h1>人的資本経営、<br><span class="b">開示</span>の前に<span class="r">計測</span>を</h1>
    <p class="sub">企業の「人的資本」可視化サーベイ</p>
    <div class="stats">{stats}</div>
    <div class="ctas"><a class="btn" href="#contact">無料で個別相談する</a><a class="btn ghost" href="#event">説明会を見る</a></div>
    <div class="by"><span>監修・販売 <img src="../assets/logo_alterna.png" alt="株式会社オルタナ"></span><span>開発・運営 <img class="reme" src="../assets/logo_reme.png" alt="株式会社リミー"></span></div>
  </div>
  <figure class="shot" style="margin:0"><img src="img/shot-dashboard.jpg" alt="組織向けダッシュボードの画面（6因子［3Ps+WAT］のスコアと前回からの差）" width="900" height="900"><figcaption>組織向けダッシュボード（画面はイメージです）</figcaption></figure>
</div></div>

<section id="bg"><div class="wrap narrow">
  <p class="eyebrow">BACKGROUND</p>
  <h2>背景・開発目的</h2>
  <p class="lead">SSBJ対応の義務化をはじめ、人的資本の「開示」を求める動きは加速しています。一方で、その前提となる「計測」——自社の従業員がいまどういう状態にあるのかを継続的に把握する仕組みは、多くの企業でまだ整っていません。</p>
  <div class="facts">
    <div><b>76.7<small>%</small></b><span>従業員サーベイを実施している企業</span></div>
    <div><b>50.6<small>%</small></b><span>実施の頻度は「年1回」が最多</span></div>
    <div><b>69.8<small>%</small></b><span>結果の使いみちは「経営会議での報告」が最多</span></div>
    <div><b>45.9<small>%</small></b><span>従業員の「これまで回答しても変化を感じない」</span></div>
  </div>
  <p>サーベイは多くの企業で行われていますが、年1回測って経営会議に報告するところで止まりがちで、従業員の半数近くが「変化を感じない」と答えています。</p>
  <p class="note">出典：パーソル総合研究所「従業員サーベイに関する定量調査」（2026年6月26日公表）。調査期間 2026年3月6日〜11日、全国20〜64歳・従業員300人規模以上の企業。実施率は経営層・人事など1,084人、頻度と結果の使いみちは1年以内に実施した企業の500人、「変化を感じない」は1年以内に実施した企業の正社員2,500人への調査。</p>
  <p>離職率や定着率は、すでに起きた結果を示す指標です。そうなる前の変化を捉える手段が、まだ足りていません。</p>
  <p>株式会社オルタナ（東京・渋谷区）は2026年9月、株式会社リミー（東京・豊島区）と業務提携し、「社員の人的資本パワー」可視化サービス {LOGO} を新たに開発・発売しました。社員一人ひとりの業務ポテンシャルである「能力／行動／創発」を数値化・可視化し、個人・組織・会社全体の人的資本力と各指標の推移をまとめてグラフィック化し、さらには言語化（アドバイス）する総合サービスです。</p>
  <div class="name" style="margin-top:26px"><img src="../assets/logo_belong.png" alt="be-long"><div><h3 style="margin:0 0 4px">名前に込めた思い</h3><p style="margin:0">優秀な人材に「より長く」働いてもらい、さらに組織に対する「所属意識」や安心感を高めつつ、組織の成長性を高められることを目指した名前です。</p></div></div>
</div></section>

<section class="soft" id="why"><div class="wrap">
  <p class="eyebrow">WHY HUMAN CAPITAL</p>
  <h2>なぜ今、人的資本経営なのか？</h2>
  <p class="lead"><b>企業価値を高める鍵は、「今いる従業員」の活躍です。</b></p>
  <p>人的資本経営は、人材を「資本」と捉え、能力を最大限に引き出す経営です。本質は、従業員の状態を計測し、企業価値へつなげること。</p>
  <ol class="chain">
    <li class="top"><span class="tag">{LOGO}が測るところ</span>今いる従業員の活躍</li>
    <li>エンゲージメント<wbr>向上</li>
    <li>生産性・<wbr>創造性向上</li>
    <li>顧客満足・<wbr>サービス<wbr>品質向上</li>
    <li>業績・<wbr>企業価値向上</li>
    <li class="end">顧客・投資家<wbr>からの評価</li>
  </ol>
  <p class="chain-msg">開示のためではなく、<br>従業員の活躍を、<wbr>企業価値へつなげる<wbr>経営です。</p>
</div></section>

<section id="about"><div class="wrap">
  <p class="eyebrow">FEATURES</p>
  <h2>{LOGO}の特長</h2>
  <div class="two">
    <div>
      <p>{LOGO}は、全従業員を対象に、社員一人ひとりの状態を6因子［3Ps+WAT］で計測します。設問は30問・所要10分。結果は本人向けレポート、管理者向けレポート、組織向けダッシュボードの3つの形で返し、1on1や改善施策につなげます。</p>
      <p>測って終わりにはしません。まず測り（Check）、結果をもとに上司が部下一人ひとりと向き合って改善し（Act）、次の施策を決めて（Plan）、続ける（Do）。そして最短90日ごとにまた測る。PDCAのチェックから始めることで、人材版伊藤レポート2.0が挙げる「社員エンゲージメントの定期的な把握」を仕組みにしています。</p>
      <div class="cycle" aria-label="PDCAのチェックから始める"><span>C 診断</span><span>A 改善</span><span>P 施策</span><span>D 継続</span></div>
      <p class="note">最短90日ごと〜最長180日ごとに、同じものさしで繰り返し測ります。流れのくわしくは<a href="#process">「仕組み」</a>をご覧ください。</p>
      <div class="anytime"><b>24時間<br><small>いつでも閲覧</small></b><p>企業ごとに専用のURLとパスワードを発行します。24時間いつでも、好きなタイミングでダッシュボード・診断結果をご覧いただけます。<a href="#login">ログインのしかた</a></p></div>
    </div>
    <div>
      <h3>6因子モデル［3Ps+WAT］</h3>
      {factor_fig()}
      <figure class="fradar"><div>{radar_svg(360)}</div><figcaption>結果は、この6因子［3Ps+WAT］のレーダーチャートで届きます。前回（点線）と今回を重ねて、変化が一目で分かります（見本・数字は架空）。</figcaption></figure>
      <p style="font-size:15px">6因子［3Ps+WAT］は、働きやすさを決める「負担」と「支え」の理論（JD-Rモデル）と、働きがいの国際的なものさし（UWES）——この2つを参考に、人的資本経営に必要な視点で再構成した独自のモデルです。「辞めないか」だけでなく「活躍できているか」まで測ることを狙いとしています。</p>
    </div>
  </div>
</div></section>

<section class="soft" id="process"><div class="wrap">
  <p class="eyebrow">HOW IT WORKS</p>
  <h2>仕組み：PDCAのチェックから始める</h2>
  <p class="lead">一般的なエンゲージメント調査は、全社で測って集計し、全社の施策を考えるところまでが中心です。{LOGO}は、まず測る（Check）ことから始め、「上司が部下一人ひとりと向き合う」プロセスを流れに組み込んで、C→A→P→D の順に回します。</p>
  <ol class="pdca">
    <li style="--pc:#1f4d3f"><i>C</i><div><em>Check</em><b>AI診断</b><span class="who">全従業員</span><p>6因子モデル［3Ps+WAT］で、一人ひとりの状態を診断します。30問・約10分。本人・上司・組織に、それぞれのレポートが届きます。</p></div></li>
    <li style="--pc:#d86a1c"><i>A</i><div><em>Act</em><b>これまでの問題点を改善</b><span class="who">上司 × 本人</span><p>本人へAIレポート：自己理解と行動変容を支援。<br>管理者へAIレポート：上司が部下一人ひとりの状態と変化をつかみ、1on1・マネジメント施策を支援します。</p></div></li>
    <li style="--pc:#1E4E79"><i>P</i><div><em>Plan</em><b>新しい人的施策の導入</b><span class="who">上司 × 本人／組織</span><p>1on1で本人と次の一手を決め、フォロー施策を実施します。組織はダッシュボードをもとに、組織・制度の改善施策を進めます。</p></div></li>
    <li style="--pc:#6f9e86"><i>D</i><div><em>Do</em><b>真の人的資本経営へ（PDCAを継続）</b><span class="who">組織全体</span><p>定着率・活躍の向上、離職リスクの低減、人的資本開示への活用。最短90日ごとに、また Check から繰り返します。</p></div></li>
  </ol>
  <p class="pd-loop">「計測 → 改善 → 再計測」を繰り返すことで、従業員の活躍と組織成長を継続的に支援 → 真の人的資本経営へ</p>
  <div class="pd-vs">
    <div><b>一般的な使い方</b><p>測る → 全社の集計 → 全社の施策</p></div>
    <div class="b"><b>{LOGO}</b><p>Check 診断 → <strong>Act 上司が一人ひとりと向き合う（1on1）</strong> → Plan 施策 → Do 継続 → また Check</p></div>
  </div>
  <p class="note">※「一般的な使い方」は年1回の全社調査のよくある使い方を示したものです。調査の内容や使い方は会社によって異なります。詳しい回答内容は本人のレポートにだけ含まれ、上司に共有されるのは集計したスコアと傾向です。最短90日ごと〜最長180日ごとに繰り返し測ります。</p>
</div></section>

<section id="ito"><div class="wrap">
  <p class="eyebrow">ITO REPORT 2.0</p>
  <h2>人材版伊藤レポート2.0との連関性</h2>
  <p>経済産業省の「人材版伊藤レポート2.0」は、人的資本経営に向けて「3つの視点」と「5つの共通要素」を示しています。{LOGO}は、3つの視点のすべてと、5つの共通要素のうち「動的な人材ポートフォリオ」「知・経験のD&amp;I」「社員エンゲージメント」に強く連関します。「リスキル・学び直し」「時間や場所にとらわれない働き方」にも、確かめる数字として使えます。</p>
  {ito()}
  <p class="note">出典：経済産業省「人的資本経営の実現に向けた検討会 報告書 〜人材版伊藤レポート2.0〜」（2022年5月）。3つの視点・5つの共通要素の番号は同報告書（本文8ページ）の番号。同報告書はチェックリストではなく、取組のアイデアとして示されたものです。</p>
</div></section>

<section class="soft" id="diff"><div class="wrap narrow">
  <p class="eyebrow">COMPARISON</p>
  <h2>一般的なエンゲージメント調査と、{LOGO}の違い</h2>
  <p>いちばんの違いは、測ったあとです。{LOGO}は上司が部下一人ひとりと向き合う1on1までを流れに組み込み、繰り返し測ってPDCAを回します。置き換えるものではなく、組み合わせて使えます。</p>
  <div class="tablewrap"><table class="cmp">
    <thead><tr><th></th><th>一般的なエンゲージメント調査<br><span style="font-weight:400">全社の「健康診断」</span></th><th class="b">{LOGO}<br><span style="font-weight:400">チームの「体温計」（30問・約10分）</span></th></tr></thead>
    <tbody>
      <tr><th>回し方</th><td>年に1回測り、全社の施策を考える</td><td class="b">Check→Act→Plan→Do を繰り返す（PDCAのチェックから始める）</td></tr>
      <tr><th>上司の役割</th><td>全社の結果の共有を受ける</td><td class="b">部下一人ひとりの状態と変化をつかみ、1on1で本人と次の一手を決める</td></tr>
      <tr><th>測る間隔</th><td>年に1回</td><td class="b">最短90日ごと（最長180日ごと）に繰り返し測る</td></tr>
      <tr><th>分かること</th><td>その時点の全社の状態</td><td class="b">前回からの変化。打ち手が効いたか</td></tr>
      <tr><th>結果を受け取る人</th><td>全社の集計を中心に</td><td class="b">本人・上司・組織、それぞれにレポート</td></tr>
      <tr><th>結果のあと</th><td>全社の施策を考える</td><td class="b">上司と本人の1on1で、次の一手を決める</td></tr>
    </tbody>
  </table></div>
  <p class="note">※左の列は年1回の全社調査の一般的な使い方を示したものです。調査の内容や使い方は会社によって異なります。</p>
  <h3 style="margin-top:34px">ほかのサーベイサービスとの比較</h3>
  <p>組織の状態を測るサービスは、大きく2つの型に分かれます。{LOGO}は、人的資本を同じものさしで測り続け、施策の効果と開示につなげる型です。</p>
  <div class="tablewrap"><table class="cmp cmp3">
    <thead><tr><th></th><th>パルスサーベイ型<br><span style="font-weight:400">短い質問を、毎月など高い頻度で</span></th><th>組織診断型<br><span style="font-weight:400">部署や会社の課題を見る</span></th><th class="b">{LOGO}<br><span style="font-weight:400">6因子［3Ps+WAT］・30問</span></th></tr></thead>
    <tbody>
      <tr><th>得意なこと</th><td>一人ひとりの変化に気づく</td><td>組織の課題を見つけ、施策を考える</td><td class="b">組織の状態を同じものさしで測り続け、施策の効果を確かめる</td></tr>
      <tr><th>測るもの</th><td>サービスごとの短い設問</td><td>サービスごとの組織診断の設問</td><td class="b">6因子［3Ps+WAT］（JD-Rモデルと UWES を参考に再構成）</td></tr>
      <tr><th>結果が届く先</th><td>主に人事・管理者</td><td>主に人事・経営・部署の責任者</td><td class="b">本人・管理者・組織、それぞれにレポート</td></tr>
      <tr><th>変化が出たら</th><td>アラートで知らせる</td><td>組織の施策につなげる</td><td class="b">管理者向けレポートで、1on1での対話やフォロー施策を提案</td></tr>
      <tr><th>人材版伊藤レポート2.0・開示</th><td>サービスによって異なる</td><td>サービスによって異なる</td><td class="b">3つの視点と共通要素に連関。スコア・推移・有報記載用のテキストを毎回</td></tr>
    </tbody>
  </table></div>
  <p class="note">※各社の公式サイトの記載をもとに、一般的な傾向を型として整理したものです。サービスの設定や使い方によって異なります。</p>
</div></section>

<section id="disclosure"><div class="wrap narrow">
  <p class="eyebrow">DISCLOSURE</p>
  <h2>人的資本の開示にも使える数字に</h2>
  <p>同じものさしで測り続けた数字は、開示で求められる「指標」と「その推移」の材料になります。</p>
  <div class="disc">
    <div class="box"><b>{LOGO}が毎回出すもの</b><ul><li>6因子［3Ps+WAT］のスコア</li><li>前回との差（推移）</li><li>部署・組織ごとの傾向</li><li>有報記載用のテキスト</li></ul></div>
    <div class="arw">➜<br>開示の<br>材料に</div>
    <div class="box r"><b>開示で求められていること</b><ul><li>できるだけ定量的な指標と目標を置く</li><li>人材戦略の進み具合と効果を把握する</li><li>自社固有の指標と、他社と比べられる指標の両方を示す</li></ul></div>
  </div>
  <p class="note">使える場：有価証券報告書のサステナビリティ欄（人的資本）／統合報告書／サステナビリティレポート。出典：内閣官房・金融庁・経済産業省「人的資本可視化指針（改訂版）」（2026年3月23日）。開示する内容の最終判断は貴社で行ってください。</p>
</div></section>

<section class="soft" id="outputs"><div class="wrap">
  <p class="eyebrow">OUTPUTS</p>
  <h2>{LOGO}で得られる3つのアウトプット</h2>
  <div class="outs">
    <div class="out"><div class="ph radar">{radar_svg()}</div><div class="bd"><h3>① 本人向けレポート</h3><p class="s">自己理解を深め、行動変容を促す</p><ul><li>6因子［3Ps+WAT］の状態をわかりやすく可視化</li><li>強み・伸ばすポイントを具体的に指示</li><li>行動のヒントで前向きな一歩に繋げる</li></ul></div></div>
    <div class="out"><div class="ph"><img src="img/shot-manager-advice.jpg" alt="管理者向けレポートの「今の状態」と「次の2週間で」の画面" loading="lazy"></div><div class="bd"><h3>② 管理者向けレポート</h3><p class="s">1on1・施策立案を支援</p><ul><li>部下との状態と変化を可視化</li><li>課題リスクや背景を早期に把握</li><li>1on1での対話やフォロー施策を提案</li></ul></div></div>
    <div class="out o3"><div class="ph"><img src="img/shot-dashboard.jpg" alt="組織向けダッシュボードの画面" loading="lazy"></div><div class="bd"><h3>③ 組織向けダッシュボード</h3><p class="s">組織の状態をリアルタイムに把握</p><ul><li>組織全体のエンゲージメント推移</li><li>部門・属性別の比較・分析</li><li>施策の効果検証と改善サイクルを加速</li><li><a href="#kpi5">人的資本KPIの5つのスコア</a>も、この画面で</li></ul></div></div>
  </div>
  <div class="kpi-link" aria-hidden="true"><span>▼ ③ 組織向けダッシュボードの中身</span></div>
  <div class="kpis" id="kpi5">
    <h3><span class="n3">③</span>組織向けダッシュボードの中身：人的資本経営に使える、5つのスコア</h3>
    <p>③の組織向けダッシュボードでは、6因子［3Ps+WAT］のスコアに加えて、人的資本のKPIとして使える5つのスコアを毎回お出しします。人的資本可視化指針（改訂版）は、幅広い企業に開示が期待される指標の1つに「従業員エンゲージメントスコア」を挙げています。</p>
    <figure class="kpishot"><div class="kpiscroll"><img src="img/shot-kpi5.jpg" alt="組織向けダッシュボードの5つのスコア（エンゲージメントスコア・オンボーディング定着率・マネジメントアクション実施率・早期離職リスク検知率・職場環境スコア）と目標の達成・未達" width="1068" height="210" loading="lazy"></div><p class="swipe">← 横にスクロールできます →</p><figcaption>組織向けダッシュボードの5つのスコア。目標に対して「達成／未達」が並びます（画面はイメージ・数字は架空）</figcaption></figure>
    <ul>
      <li><b>① エンゲージメントスコア</b><span class="d">6因子の平均点。組織全体の状態を1つの数字で見ます</span><span class="m">1〜5点・高いほど良い／目安 3.5以上</span></li>
      <li><b>② オンボーディング定着率</b><span class="d">「この職場で働き続けたい」という意思が十分に高い人の割合</span><span class="m">％・高いほど良い／目安 80%以上</span></li>
      <li><b>③ マネジメントアクション実施率</b><span class="d">月次レポートで提案したアクションを、管理者がどれだけ実施したか</span><span class="m">％・高いほど良い／目安 70%以上</span></li>
      <li><b>④ 早期離職リスク検知率</b><span class="d">パーパスの理解度・行動変容・働き続けたい意思のいずれかが低い人の割合。早めに気づくための数字です</span><span class="m">％・低いほど良い／目安 20%以下</span></li>
      <li><b>⑤ 職場環境スコア</b><span class="d">組織との共有度と心理的安全性の平均点。人間関係の量と質を見ます</span><span class="m">1〜5点・高いほど良い／目安 3.5以上</span></li>
    </ul>
    <p class="kpi-more">どのスコアも前期との差が並び、中期目標の値を貴社で設定できます。CSV・PDFでの保存と、有価証券報告書の記載用テキストのコピーもボタン1つです。</p>
    <p class="note">目安は{LOGO}の推奨値で、貴社の方針に合わせて変更できます。出典：内閣官房・金融庁・経済産業省「人的資本可視化指針（改訂版）」（2026年3月23日）p.12。開示する内容の最終判断は貴社で行ってください。</p>
  </div>
  <p class="note" style="margin-top:12px">画面・図はイメージです。人名・数字は架空のものです。</p>
</div></section>

<section id="login"><div class="wrap narrow">
  <p class="eyebrow">LOGIN</p>
  <h2>ご利用開始とログインのしかた</h2>
  <p>ご契約のあと、貴社の{LOGO}担当者1名が登録します。読むのに1分、登録は5分です。</p>
  <ol class="steps">
    <li><b>招待メールが届く</b><p>担当者あてに、貴社専用の企業登録URLが届きます（1回だけ使えます。発行から30日で使えなくなります）。</p></li>
    <li><b>企業登録をする（約5分）</b><p>URLを開き、会社名・担当者名・担当者のメールアドレスを入力します。</p></li>
    <li><b>登録完了メールで、URLとパスワードを受け取る</b><p>管理画面のURLとパスワードが届きます。パスワードはあとから再表示できないので、大切に保管してください。</p></li>
    <li><b>管理画面のURLを開き、パスワードを入れて「ログイン」</b><p>最初に「スタートガイド」が出ます。組織向けダッシュボード（KPIの画面）も同じパスワードで開けます。終わったら右上の「ログアウト」を押してください。</p></li>
    <li><b>従業員を登録する</b><p>名前・メールアドレス・部署を登録すると、従業員に本人専用の回答リンクが自動でメールで届きます。</p></li>
  </ol>
  <div class="loginfaq">
    <p><b>従業員にログインは要りますか？</b><br>要りません。メールで届く本人専用のリンクを開いて、30問に答えるだけです。結果のレポートもメールで届きます。</p>
    <p><b>パスワードを忘れたら？</b><br>{LOGO}事務局（オルタナ総研内）にご連絡ください。再発行します。</p>
  </div>
</div></section>

<section class="soft" id="recs"><div class="wrap narrow">
  <p class="eyebrow">FOR YOU</p>
  <h2>こんな方におすすめです</h2>
  <ul class="recs">
    <li>人的資本に関する取り組みを、開示対応の一歩先へ進めたい方</li>
    <li>サーベイは実施しているが、結果が施策に結びついていない方</li>
    <li>部署や属性によって定着・活躍に差が出ている理由を掴みたい方</li>
  </ul>
</div></section>

<section id="event"><div class="wrap narrow">
  <p class="eyebrow">SEMINAR</p>
  <h2>説明会のご案内</h2>
  {event_block()}
</div></section>

<section class="soft" id="data"><div class="wrap narrow">
  <p class="eyebrow">DATA &amp; TEAM</p>
  <h2>データの取り扱いと提供体制</h2>
  <p>{LOGO}は株式会社オルタナが監修・販売、株式会社リミーが開発・運営しています。オルタナのスタッフは、調査の回答データを見ることはできません。</p>
  <div class="team">
    <div><p class="role">監修・販売</p><img src="../assets/logo_alterna.png" alt="alterna"><b>株式会社オルタナ</b>（東京・渋谷区）<br><span class="note">サステナビリティ専門メディア「オルタナ」を発行。<a href="https://www.alterna.co.jp/175382/" target="_blank" rel="noopener">オルタナの紹介記事</a></span></div>
    <div><p class="role">開発・運営</p><img class="reme" src="../assets/logo_reme.png" alt="リミー"><b>株式会社リミー</b>（東京・豊島区）<br><span class="note">代表取締役 四戸美穂。<a href="../company">会社概要</a></span></div>
  </div>
</div></section>

<section id="faq"><div class="wrap narrow">
  <p class="eyebrow">FAQ</p>
  <h2>よくあるご質問</h2>
  <div class="faq">{faq_html()}</div>
</div></section>

<section id="contact"><div class="wrap">
  <div class="contact">
    <div>
      <h2>お問い合わせ・個別相談</h2>
      <p>導入までのプロセスや予算を、30分でご説明します（無料・随時・オンライン）。</p>
      <a class="btn" href="{MAILTO}">メールで相談する</a>
      <p class="mail">お問い合わせ：be-long事務局（オルタナ総研内）<br><a href="mailto:{MAIL}">{MAIL}</a></p>
    </div>
    <div>
      <p style="margin:0 0 8px;font-weight:700">フライヤー（A4・表裏）</p>
      <div class="fly"><a href="be-long_flyer.pdf" target="_blank" rel="noopener"><img src="img/flyer-front.jpg" alt="be-long フライヤー 表面" loading="lazy"></a><a href="be-long_flyer.pdf" target="_blank" rel="noopener"><img src="img/flyer-back.jpg" alt="be-long フライヤー 裏面" loading="lazy"></a></div>
      <p style="margin:8px 0 0;font-size:14px"><a href="be-long_flyer.pdf" target="_blank" rel="noopener">フライヤー（PDF）をダウンロード</a></p>
    </div>
  </div>
  <p class="note" style="margin-top:16px">※本サービスの導入による特定の効果を保証するものではありません。</p>
</div></section>

<footer><div class="wrap">
  <span>監修・販売：株式会社オルタナ／開発・運営：<a href="../" style="margin:0">株式会社リミー</a></span>
  <span><a href="../reme/">定着診断 リミー</a><a href="../privacy">プライバシーポリシー</a><a href="../company">会社概要</a></span>
</div></footer>
<script>{JS}</script>
</body>
</html>
'''


if __name__ == '__main__':
    prep_images()
    s = page()
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(s)
    print('wrote belong/index.html', len(s))

# -*- coding: utf-8 -*-
"""リミーのメディア /media/ を作る（2026-11-24）。名前は NAME を直す（メニューとフッターは build_pages.py）。
取材記事は INTERVIEWS に1件足す（公開の許可をもらったものだけ。作り話は載せない）。
実行: python3 _build/build_media.py（リポジトリ直下で）
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pages import head, NAV, FOOTER, ROOT

NAME = 'WHY WE STAY'
SUB = 'いる理由'
TAG = '人が続く会社に、そのわけを聞く。'
# dict(slug, company, industry, person, title, desc, img, date, body)
INTERVIEWS = []
COLUMNS = [
 dict(slug='rishokuritsu-2025', cat='データ', date='2026.11.24', title='離職率が高い業種、低い業種。16業種を並べると何が見えるか',
      desc='厚生労働省の雇用動向調査（2025年）から、16業種の離職率を並べました。'),
 dict(slug='hajimeru-riyu', cat='編集部から', date='2026.11.24', title='辞めた理由ではなく、続いている理由を聞きたい',
      desc='このメディアを始める理由を、編集長の四戸美穂が書きました。'),
]
QUESTIONS = ['いま、どんな仕事を、どんな人たちで続けていますか', '「人が続くようになった」と感じたのは、いつ、何がきっかけでしたか',
             'うまくいかなかったことは何ですか。そこから何を変えましたか', '入社した人が最初の3か月をどう過ごすか、決めていることはありますか',
             'これから入る人に、どんなふうに働いてほしいですか']
CSS = '''
<style>
/* メディアだけの色（会社のロゴ・メニュー・フッターは元の色のまま） */
.m-hero,section,.art{--navy:#2E2C2A;--accent:#96590B;--accent-soft:#EFE9DC;--soft:#EFE9DC;--line:#D8CFBC;--ink:#24221F;--muted:#615C54;color:var(--ink)}
body,.art{background:#FAF8F3} footer.site{background:#fff}
section:not(.soft){background:#FAF8F3}
section .btn-primary{background:#2E2C2A;border-color:#2E2C2A;color:#fff}
section a:not(.btn):not(.m-card),.art a{color:#96590B}
.m-hero{background:#2E2C2A;padding:34px 0 30px} .m-hero .wrap{display:flex;align-items:end;justify-content:space-between;gap:28px;flex-wrap:wrap}
.m-hero h1{font-size:clamp(36px,5vw,54px);letter-spacing:.03em;white-space:nowrap;margin:0;line-height:1.2}
.m-hero,.m-hero h1,.m-hero p{color:#fff} .m-hero .sub{font:700 21px "Noto Serif JP",serif;color:#EDB83D;letter-spacing:.16em}
.m-hero .tag{font-size:16px;font-weight:700;margin-top:6px} .m-hero .btn-primary{background:#EDB83D;border-color:#EDB83D;color:#24221F}
.fig{display:block;width:100%;height:auto;border-radius:6px;margin:8px 0 28px}
.fig.num{overflow:hidden;aspect-ratio:16/9} .num svg,.m-card .pic svg{display:block;width:100%;height:100%}
.m-by{display:flex;align-items:center;gap:20px;margin-top:40px;border-top:1px solid var(--line);padding-top:24px;font-size:14px} .m-by img{width:112px;height:112px;border-radius:50%;object-fit:cover;flex:none} .m-by b{font-size:18px}
.m-ask{display:grid;grid-template-columns:7fr 5fr;gap:36px;align-items:center;margin-top:34px} .m-ask img{margin:0}
.m-sec{padding:36px 0 0} .m-sec h2{font-size:21px;margin-bottom:16px;padding-left:14px}
.m-top{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:24px} .m-side{display:grid;gap:24px;grid-template-rows:auto 1fr}
.m-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.m-card{display:flex;flex-direction:column;text-decoration:none;color:var(--ink);background:#fff;border:1px solid #D8CFBC;border-radius:6px;overflow:hidden;transition:box-shadow .2s}
.m-card:hover{box-shadow:0 10px 28px rgba(36,34,31,.16)} .m-card:hover h3{text-decoration:underline;text-underline-offset:4px}
.m-card .pic{aspect-ratio:16/9;overflow:hidden;flex:none;background:var(--accent-soft);border-bottom:1px solid #D8CFBC} .m-card .pic img{display:block;width:100%;height:100%;object-fit:cover}
.m-card .t{padding:16px 18px 18px} .m-card small{font-size:12.5px;color:var(--muted);display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.m-card small b{background:var(--accent);color:#fff;padding:1px 10px;border-radius:3px;font-size:12px}
.m-card h3{font-size:17px;line-height:1.55;margin:9px 0 0} .m-card p{display:none}
.m-card.lead{margin:0} .m-card.lead .pic{flex:1 1 auto;min-height:0} .m-card.lead .t{padding:22px 26px 26px} .m-card.lead h3{font-size:27px;margin-top:12px} .m-card.lead p{display:block;font-size:15px;color:var(--muted);margin-top:8px}
.m-card.call{background:#2E2C2A;border-color:#2E2C2A} .m-card.call .pic{border-color:#2E2C2A} .m-card.call h3{color:#fff} .m-card.call small{color:#EDB83D;font-weight:700}
.m-steps{counter-reset:s;list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:20px}
.m-steps li{counter-increment:s;border-top:4px solid var(--accent);background:#fff;padding:16px;font-size:14.5px}
.m-steps li::before{content:counter(s);display:block;font:700 26px "Noto Serif JP",serif;color:var(--accent)}
.m-steps b{display:block;color:var(--navy);font-size:16px}
.m-q{padding-left:1.4em;margin-top:8px} .m-q li{margin-bottom:8px}
.m-band{background:#2E2C2A;padding:16px 0} .m-band a{color:#fff;text-decoration:none;display:inline-flex;align-items:baseline;gap:14px;font:700 22px "Noto Serif JP",serif;letter-spacing:.03em} .m-band span{font-size:15px;color:#EDB83D;letter-spacing:.14em}
.art{padding:52px 0 72px} .art h1{font-size:clamp(25px,3.6vw,36px);margin:6px 0 24px} .art h2{margin:44px 0 14px;border-left:5px solid var(--accent);padding-left:16px} .art p{margin-bottom:18px}
.bars{width:100%;height:auto;margin:8px 0}
.m-note{background:var(--soft);border:1px solid var(--line);border-radius:8px;padding:18px 20px;font-size:14px;margin-top:40px}
@media(max-width:860px){.m-top{grid-template-columns:minmax(0,1fr)}.m-grid{grid-template-columns:1fr 1fr}.m-steps{grid-template-columns:1fr 1fr}}
@media(max-width:700px){.m-ask,.m-grid{grid-template-columns:minmax(0,1fr)}.m-card.lead .t{padding:18px}.m-card.lead h3{font-size:21px}}
@media(max-width:480px){.m-steps{grid-template-columns:1fr}}
</style>'''
MAIL = 'mailto:miho.shinohe@remenow.com?subject=%E5%8F%96%E6%9D%90%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6'  # 件名「取材について」
# 厚生労働省 令和7(2025)年雇用動向調査結果の概況 表4-2「計」の離職率（2026-11-24 に PDF と照合）
DATA = [('宿泊・飲食', 23.7), ('サービス業（その他）', 21.2), ('生活関連・娯楽', 20.1), ('教育・学習支援', 15.1), ('医療・福祉', 14.3),
        ('不動産・物品賃貸', 12.1), ('卸売・小売', 11.9), ('学術・専門技術', 11.7), ('情報通信', 10.4), ('鉱業・採石', 10.2), ('製造', 9.8),
        ('運輸・郵便', 9.0), ('電気・ガス・水道', 8.8), ('建設', 8.7), ('複合サービス', 8.6), ('金融・保険', 6.6)]


def bars():
    row, x0, k = 30, 190, 17
    o = ''
    for i, (n, v) in enumerate(DATA):
        y = i * row + 6
        c = '#C98A12' if v > 13.7 else '#2E2C2A'
        o += (f'<text x="{x0-10}" y="{y+16}" text-anchor="end" font-size="14" fill="#24221F">{n}</text>'
              f'<rect x="{x0}" y="{y}" width="{v*k:.1f}" height="21" rx="2" fill="{c}"/>'
              f'<text x="{x0+v*k+6:.1f}" y="{y+16}" font-size="14" font-weight="700" stroke="#FAF8F3" stroke-width="5" paint-order="stroke" fill="{'#8A5208' if v > 13.7 else '#2E2C2A'}">{v}%</text>')
    h = len(DATA) * row + 8
    ax = x0 + 13.7 * k
    return (f'<svg class="bars" viewBox="0 0 660 {h+26}" role="img" aria-label="16業種の離職率（2025年）">'
            f'<line x1="{ax}" x2="{ax}" y1="0" y2="{h}" stroke="#24221F" stroke-dasharray="4 4"/>{o}'
            f'<text x="{ax}" y="{h+18}" text-anchor="middle" font-size="13" fill="#24221F">全体 13.7%</text></svg>')


def number_pic():
    """データ記事の絵：数字を大きく、下に16業種の棒（DATA から）"""
    o = ''.join(f'<rect x="{80+i*41}" y="{500-v*8.2:.0f}" width="29" height="{v*8.2:.0f}" fill="{"#EDB83D" if v > 13.7 else "#7C7872"}"/>' for i, (n, v) in enumerate(DATA))
    return ('<svg viewBox="0 0 800 520" preserveAspectRatio="xMidYMid slice" role="img" aria-label="2025年の離職率は全体で13.7%">'
            '<rect x="-400" y="-400" width="1600" height="1400" fill="#2E2C2A"/>' + o +
            '<line x1="80" x2="724" y1="500" y2="500" stroke="#FAF8F3" stroke-width="3"/>'
            '<text x="724" y="128" text-anchor="end" font-size="30" font-weight="700" fill="#EDB83D">2025年の離職率</text>'
            '<text x="724" y="268" text-anchor="end" font-size="150" font-weight="700" font-family="Noto Serif JP,serif" fill="#fff">13.7<tspan font-size="84">%</tspan></text></svg>')


ART = {}
ART['rishokuritsu-2025'] = f'''
<div class="fig num">{number_pic()}</div>
<p>2025年の1年間に会社を離れた人の数は、年初に働いていた人の数の<strong>13.7%</strong>にあたります。前の年の14.2%から0.5ポイント下がりました。</p>
<h2>業種で、3倍以上の差があります</h2>
{bars()}
<p class="src">出典：厚生労働省「<a href="https://www.mhlw.go.jp/toukei/itiran/roudou/koyou/doukou/26-2/dl/gaikyou.pdf" target="_blank" rel="noopener">令和7（2025）年雇用動向調査結果の概況</a>」表4-2（パートタイムを含む常用労働者の計、2026年11月24日に利用）を株式会社リミーが加工して作成。業種名を短くし、離職率の高い順に並べてグラフにしました。全体より高い業種をからし色、低い業種を墨色で示しました。</p>
<p>いちばん高い「宿泊・飲食」は23.7%、いちばん低い「金融・保険」は6.6%。パートで働く人の割合も業種によって違うので、この差がそのまま職場の良し悪しを表すわけではありません。</p>
<h2>平均は、自分の会社の答えにはなりません</h2>
<img class="fig" src="assets/wws_keiei.webp" width="1200" height="670" alt="社員の働く様子を見つめる経営者のイラスト" loading="lazy">
<p>13.7%という数字は、自社がどのあたりかを知るには役に立ちます。けれども、次に何を変えるかは教えてくれません。それを知っているのは、同じ業種で実際に人が続いている会社です。</p>
<p>だからこのメディアでは、数字を入口にして、現場で何をしてきたのかを一社ずつ聞いていきます。</p>'''
ART['hajimeru-riyu'] = '''
<img class="fig" src="assets/wws_editor.webp" width="1200" height="675" alt="編集長 四戸美穂">
<p>51歳で、もう一度採用市場に立ちました。そのとき見えたのは、入社した後の支えが設計されていない会社の多さです。力を発揮できるかどうかが、上司の勘や相性で決まっていました。</p>
<p>これは個人の問題ではありません。仕組みの問題です。</p>
<h2>続いている会社には、理由がある</h2>
<img class="fig" src="assets/wws_asa.webp" width="1200" height="670" alt="朝の職場で声をかけ合う人たちのイラスト" loading="lazy">
<p>人が辞めた話は、よく語られます。退職の理由も調べられています。一方で、人が続いている会社が何をしてきたのかは、当たり前の毎日に埋もれて、外にはなかなか出てきません。</p>
<p>続いている理由は、立派な制度とは限らないはずです。朝の声のかけ方かもしれないし、仕事の渡し方かもしれない。やめてみたことかもしれません。そこを聞きたいと思いました。</p>
<h2>人は、コストではなく投資</h2>
<img class="fig" src="assets/wws_watasu.webp" width="1200" height="670" alt="先輩が新人に仕事を教えるイラスト" loading="lazy">
<p>私は会社員として、測って、決めて、動いて、また測るという型で現場の数字を動かしてきました。人への投資も同じで、何をしたら何が変わったのかが分かれば、ほかの会社でも試せます。</p>
<p>うまくいった話だけでなく、失敗して変えた話も載せます。読んだ方が、明日一つ試せるものにします。</p>
<div class="m-by"><img src="assets/wws_miho.webp" width="240" height="240" alt="四戸美穂"><div><b>四戸 美穂</b><br>WHY WE STAY 編集長／株式会社リミー CEO &amp; Founder</div></div>'''


def out(slug, title, desc, body):
    path = 'media/' + (slug + '/' if slug else '')
    html = head(title, desc, path, CSS) + NAV + body + FOOTER
    # 1〜2階層下のページなので、相対リンクをサイト直下から始める
    html = re.sub(r'(href|src)="(?!https?:|mailto:|#|/)', lambda m: m.group(1) + '="/', html)
    d = os.path.join(ROOT, path)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', path)


def card(slug, cat, date, title, desc, pic, cls=''):
    return (f'<a class="m-card{cls}" href="media/{slug}/"><div class="pic">{pic}</div><div class="t"><small><b>{cat}</b>{date}</small>'
            f'<h3>{title}</h3><p>{desc}</p></div></a>')


def article(a, cat, body):
    out(a['slug'], a['title'] + '｜' + NAME, a['desc'], f'''<div class="m-band"><div class="wrap"><a href="media/">{NAME}<span>{SUB}</span></a></div></div><article class="art"><div class="narrow"><p class="src"><a href="media/">記事一覧</a>　/　{cat}　{a['date']}</p><h1>{a['title']}</h1>{body}
<div class="m-note"><b>お話を聞かせてくださる会社を探しています。</b><br>取材も掲載も無料、オンラインで30分です。<a href="media/#shuzai">取材について見る</a></div></div></article>''')


PICS = {'rishokuritsu-2025': number_pic(), 'hajimeru-riyu': '<img src="assets/wws_editor.webp" alt="編集長 四戸美穂">'}
# 並べ方：1本目を大きく、2本目と取材の募集を右に、3本目からは4列。取材記事は別の段にまとめる
CALL = ('<a class="m-card call" href="media/#shuzai"><div class="pic"><img src="assets/wws_hero.webp" alt=""></div>'
        '<div class="t"><small>取材のご案内</small><h3>お話を聞かせてくださる会社を探しています</h3></div></a>')
allc = [card(c['slug'], c['cat'], c['date'], c['title'], c['desc'], PICS[c['slug']], ' lead' if k == 0 else '') for k, c in enumerate(COLUMNS)]
top = f'<section class="m-sec"><div class="wrap"><div class="m-top">{allc[0]}<div class="m-side">{"".join(allc[1:2])}{CALL}</div></div></div></section>'
more = f'<section class="m-sec"><div class="wrap"><h2>最新記事</h2><div class="m-grid">{"".join(allc[2:])}</div></div></section>' if allc[2:] else ''
ivs = ''.join(card(i['slug'], i['industry'], i['date'], i['title'], i['company'] + '　' + i['person'],
                   '<img src="' + i['img'] + '" alt="">') for i in INTERVIEWS)
iv_sec = f'<section class="m-sec"><div class="wrap"><h2>取材</h2><div class="m-grid">{ivs}</div></div></section>' if ivs else ''
qs = ''.join(f'<li>{q}</li>' for q in QUESTIONS)

if __name__ == '__main__':
    out('', f'{NAME}｜{SUB}｜{TAG.rstrip(chr(12290))}', f'{NAME}（{SUB}）。{TAG}経営者・人事・現場の方に、何を変えたら人が続くようになったのかを伺います。株式会社リミー発行。', f'''
<header class="m-hero"><div class="wrap"><div><h1 lang="en">{NAME}</h1><p class="sub">{SUB}</p><p class="tag">{TAG}</p></div><a class="btn btn-primary" href="#shuzai">取材を受ける</a></div></header>
{top}{more}{iv_sec}<div style="height:56px;background:#FAF8F3"></div>
<section class="soft" id="shuzai"><div class="wrap">
<div class="eyebrow">For companies</div><h2>お話を聞かせてくださる会社を探しています</h2>
<p class="lead">大きな制度や、きれいな数字は要りません。業種も規模も問いません。取材も掲載も無料です。</p>
<ol class="m-steps"><li><b>ご連絡</b>メールで一言ください。日程を決めます。</li><li><b>取材 30分</b>オンラインで四戸がお話を伺います。</li><li><b>原稿の確認</b>公開の前に、原稿を見ていただきます。</li><li><b>公開</b>社名とサイトへのリンクを載せます。</li></ol>
<div class="m-ask"><div><h3>お聞きすること</h3><ol class="m-q">{qs}</ol></div><img class="fig" src="assets/wws_online.webp" width="1200" height="670" alt="オンラインで話を聞くイラスト" loading="lazy"></div>
<p style="margin-top:24px"><a class="btn btn-primary" href="{MAIL}">取材について連絡する</a></p></div></section>
<section style="padding:32px 0"><div class="wrap"><p class="src">「{NAME}（{SUB}）」は、社員の定着を支える診断ツール「<a href="reme/">リミー</a>」を開発・運営する株式会社リミーが発行しています。</p></div></section>''')
    for c in COLUMNS:
        article(c, c['cat'], ART[c['slug']])
    for i in INTERVIEWS:
        article(i, i['industry'], i['body'])

# -*- coding: utf-8 -*-
"""リミーのサンプルレポートのページ /reme/sample/ を作る。

  python3 _build/build_reme_sample.py

画像は reme/sample/img/ にある。本番の見せ方に合わせた5問デモ（~/reme-demo）の画面を、
架空の会社・架空の人物で撮り、要点だけに切ったもの。設問の文章と面談の3つの質問は載せない。
"""
import html as H
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from reme_fulltext import DOCS, NOTES, PERSON  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
TITLE = 'サンプルレポート｜リミー（RE:Me）'
DESC = '回答すると、本人と上司にメールが届き、面談を記録し、ダッシュボードで経過を見られます。実際に届くものの形を、架空のデータでご覧いただけます。'

STEPS = [
    ('本人に届くメール', '回答すると、本人にメールが届きます',
     ['メールのボタンから、本人専用のレポートを開きます。',
      '結果が誰に届くか、人事評価に使わないことも、メールの中で伝えます。'],
     [('mail_person.jpg', '本人に届くメールの見本')]),
    ('本人のレポート', 'メールを開くと、自分の状態が分かります',
     ['6つの因子をレーダーチャートと点数で見られます。',
      '続けて、状態の読み取りと次の一歩を文章で返します。文章の全文は、このページの下でご覧いただけます。'],
     [('report.jpg', '本人のレポートの見本。6因子のレーダーチャートと点数')]),
    ('上司に届くメール', '上司にも、部下ごとのレポートが届きます',
     ['6因子の点数と、いま何に注目するかをまとめて届けます。',
      '因子ごとのコメントと今週のアクションまで、全文を下に載せています。1問ごとの回答は、上司にも見せません。'],
     [('mail_manager.jpg', '上司に届くメールの見本')]),
    ('1on1の記録', '面談のあとは、3行で記録します',
     ['スコアの一部が低いときは、担当の上司に15分の面談をお願いします。',
      '残すのは、面談した日、本人が言ったこと、次に何をするかの3つです。記録は人事評価には使いません。'],
     [('record.jpg', '面談の記録画面の見本')]),
    ('ダッシュボード', '経営・人事は、全体の状態と対応の経過を見られます',
     ['今やること、要注視の対応状況、人的資本の5指標を1画面で確認できます。',
      '対応した結果も、再チェックで「上向き」「変わらず」「下向き」と残ります。'],
     [('dashboard.jpg', 'ダッシュボードの見本')]),
]

CSS = """
:root{--navy:#2D2D6B;--accent:#7B3F78;--soft:#F5F4FA;--line:#E4E1EC;--ink:#26263F;--muted:#62627A}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:#fff;color:var(--ink);font-family:'Noto Sans JP','Hiragino Sans',sans-serif;line-height:1.8;font-size:16px}
a{color:inherit}img{max-width:100%;display:block}
.wrap{max-width:1040px;margin:0 auto;padding:0 24px}
header.top{border-bottom:1px solid var(--line)}header.top .wrap{display:flex;justify-content:space-between;align-items:center;height:70px}
header.top img{height:34px}header.top a.back{font-size:14px;color:var(--muted);text-decoration:none}
.lead-sec{background:var(--navy);color:#fff;padding:56px 0}
.eyebrow{font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#F0C8EC;margin:0 0 12px}
h1{font-family:'Noto Serif JP',serif;font-size:clamp(28px,4.4vw,40px);line-height:1.4;margin:0 0 16px}
.lead-sec p.t{margin:0;max-width:680px}
.flow{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin:24px 0 0;padding:0}
.flow a{display:inline-block;background:rgba(255,255,255,.14);border-radius:99px;padding:5px 15px;font-size:14px;text-decoration:none}
.step{padding:64px 0;border-bottom:1px solid var(--line)}.step:nth-of-type(even){background:var(--soft)}
.step .wrap{display:grid;grid-template-columns:300px 1fr;gap:44px;align-items:start}
.txt{position:sticky;top:24px}
.n{display:inline-flex;width:34px;height:34px;align-items:center;justify-content:center;border-radius:50%;background:var(--accent);color:#fff;font-weight:700;margin-bottom:12px}
.lb{font-size:13px;font-weight:700;color:var(--accent);margin:0}
h2{font-family:'Noto Serif JP',serif;font-size:23px;line-height:1.5;color:var(--navy);margin:4px 0 12px}
.txt p.b{margin:0 0 10px;font-size:15px;color:var(--muted)}
.shot{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px;box-shadow:0 6px 24px rgba(45,45,107,.08);position:relative}
.shot img{width:100%;height:auto}
.zoom{display:none;font-size:13px;color:var(--muted);text-align:center;margin:8px 0 0}
.mark{position:absolute;top:10px;right:10px;background:var(--navy);color:#fff;font-size:11px;font-weight:700;padding:2px 10px;border-radius:99px}
.note{background:var(--soft);padding:44px 0}.note ul{margin:0;padding-left:20px;font-size:14px;color:var(--muted)}
.cta{background:var(--navy);color:#fff;text-align:center;padding:60px 0}.cta h2{color:#fff}.cta p{margin:0 0 22px}
.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;padding:14px 30px;border-radius:8px}
footer{padding:22px 0;text-align:center;font-size:13px;color:var(--muted)}
.full{padding:64px 0;background:#fff}
.full h2.big{font-family:'Noto Serif JP',serif;font-size:clamp(24px,3.6vw,32px);color:var(--navy);margin:6px 0 12px;line-height:1.45}
.full .intro{color:var(--muted);font-size:15px;margin:0 0 10px;max-width:760px}
.full ul.nt{margin:0 0 26px;padding-left:20px;font-size:13.5px;color:var(--muted)}
.grp{font-family:'Noto Serif JP',serif;font-size:24px;color:var(--navy);margin:44px 0 6px;padding-top:18px;border-top:3px solid var(--accent)}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 30px;padding:0;list-style:none}
.toc a{display:inline-block;border:1px solid var(--line);border-radius:99px;padding:5px 14px;font-size:14px;text-decoration:none;color:var(--navy);background:var(--soft)}
.doc{border:1px solid var(--line);border-radius:12px;margin:0 0 30px;overflow:hidden;box-shadow:0 6px 24px rgba(45,45,107,.06);scroll-margin-top:16px}
.doc .hd{background:var(--soft);padding:16px 20px;border-bottom:1px solid var(--line)}
.doc .tg{display:inline-block;background:var(--accent);color:#fff;font-size:12px;font-weight:700;padding:2px 10px;border-radius:99px;margin-right:6px}
.doc .tg.w{background:#fff;color:var(--muted);border:1px solid var(--line)}
.doc h3{font-size:19px;color:var(--navy);margin:8px 0 4px}
.doc .ld{font-size:14px;color:var(--muted);margin:0}
.doc .sj{padding:12px 20px;border-bottom:1px dashed var(--line);font-size:14px}
.doc .sj b{color:var(--muted);font-weight:500;margin-right:8px}
.doc .bd{padding:18px 22px 22px;font-size:15px;line-height:1.85;position:relative}
.doc .bd p{margin:0}
.doc .bd .sp{height:.8em}
.doc .bd .rule{border-top:1px solid var(--line);margin:12px 0}
.doc .bd .h{font-weight:700;color:var(--navy);font-size:16px;margin-top:6px}
.doc .bd .sh{font-weight:700;color:var(--accent);margin-top:4px}
.doc .bd .btn2{display:inline-block;background:var(--navy);color:#fff;border-radius:8px;padding:6px 18px;font-weight:700;font-size:14px;margin:4px 0}
.doc .bd .warn{background:#F9E3E3;color:#8C2B2B;border-radius:8px;padding:8px 12px;font-weight:700;font-size:14px}
.doc .bd .ph2{color:var(--muted);font-size:13px}
@media (max-width:760px){.full{padding:44px 0}.doc .bd{padding:16px}}
@media (max-width:760px){.step{padding:44px 0}.step .wrap{grid-template-columns:1fr;gap:20px}.txt{position:static}.zoom{display:block}}
"""


def step(i, s):
    label, head, body, imgs = s
    ps = ''.join(f'<p class="b">{b}</p>' for b in body)
    fig = ''.join(f'<div class="shot"><span class="mark">サンプル</span><a href="img/{f}" target="_blank" rel="noopener"><img src="img/{f}" alt="{a}" loading="lazy"></a></div><p class="zoom">画像を押すと、大きく見られます</p>' for f, a in imgs)
    return f'''<section class="step" id="s{i}"><div class="wrap">
  <div class="txt"><span class="n">{i}</span><p class="lb">{label}</p><h2>{head}</h2>{ps}</div>
  <div>{fig}</div>
</div></section>'''


def line_html(t):
    if t == '':
        return '<div class="sp"></div>'
    if set(t) == {'━'}:
        return '<div class="rule"></div>'
    e = H.escape(t)
    if t.startswith('▼'):
        return f'<p class="h">{e}</p>'
    if t.startswith('［') and t.endswith('］'):
        parts = [x.strip('［］ ') for x in t.split('］［')]
        return '<p>' + ' '.join(f'<span class="btn2">{H.escape(x)}</span>' for x in parts) + '</p>'
    if t.startswith('⚠️'):
        return f'<p class="warn">{e}</p>'
    if t.startswith('（') and t.endswith('）'):
        return f'<p class="ph2">{e}</p>'
    if t.startswith('【') and t.endswith('】'):
        return f'<p class="sh">{e}</p>'
    return f'<p>{e}</p>'


def doc_html(d):
    lines = d['body']
    # 連続する区切り線・空行を1つにまとめる
    out, prev = [], None
    for t in lines:
        k = 'rule' if t and set(t) == {'━'} else ('sp' if t == '' else 'x')
        if k != 'x' and k == prev:
            continue
        if k == 'sp' and prev == 'rule':
            continue
        out.append(t)
        prev = k
    bd = ''.join(line_html(t) for t in out)
    return f"""<article class="doc" id="{d['key']}"><div class="hd"><span class="tg">{d['who']}に</span><span class="tg w">{d['when']}</span>
<h3>{d['title']}</h3><p class="ld">{d['lead']}</p></div>
<div class="sj"><b>{"画面" if "画面" in d["subject"] or d["key"].startswith("report") else "件名"}</b>{H.escape(d["subject"])}</div>
<div class="bd"><span class="mark">見本（架空の例）</span>{bd}</div></article>"""


def group(who, head, sub):
    ds = [d for d in DOCS if d['who'] == who]
    toc = ''.join(f'<li><a href="#{d["key"]}">{d["title"]}</a></li>' for d in ds)
    return (f'<h3 class="grp" id="for-{"person" if who == "本人" else "boss"}">{head}</h3><p class="intro">{sub}</p>'
            f'<ul class="toc">{toc}</ul>' + ''.join(doc_html(d) for d in ds))


full = f"""<section class="full" id="full"><div class="wrap">
  <p class="lb">Full text</p>
  <h2 class="big">本人と上司に届く言葉を、全部ご覧ください。</h2>
  <p class="intro">見本の人物（{PERSON}さん・営業・中途・2回目の診断）に届く文章です。抜粋ではなく、メール・レポート・画面の言葉を、実際に届く形のまま全部載せています。</p>
  <ul class="nt">{''.join(f'<li>{n}</li>' for n in NOTES)}</ul>
  {group('本人', '本人に届く言葉', 'レポートの全文から、次の一歩の選び方、面談のあとの3問まで。')}
  {group('上司', '上司に届く言葉', '部下とどう向き合うか。レポートの全文、面談で聞く3つ、記録の書き方、その後の知らせ、チームで1つ変えることの例文まで。')}
</div></section>"""


flow = ''.join(f'<li><a href="#s{i}">{i}. {s[0]}</a></li>' for i, s in enumerate(STEPS, 1))
body = '\n'.join(step(i, s) for i, s in enumerate(STEPS, 1))
html = f'''<!DOCTYPE html>
<html lang="ja"><head>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-EQ9HFMXHJV"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-EQ9HFMXHJV');</script>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{TITLE}</title><meta name="description" content="{DESC}">
<link rel="canonical" href="https://remenow.tokyo/reme/sample/">
<meta property="og:type" content="website"><meta property="og:url" content="https://remenow.tokyo/reme/sample/"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{DESC}">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Noto+Serif+JP:wght@600&display=swap" rel="stylesheet">
<link rel="icon" href="/favicon.ico">
<style>{CSS}</style></head><body>
<header class="top"><div class="wrap"><a href="/reme/"><img src="/assets/logo_reme.png" alt="リミー"></a><a class="back" href="/reme/">リミーのページへ戻る</a></div></header>
<section class="lead-sec"><div class="wrap">
  <p class="eyebrow">Sample report</p>
  <h1>実際に届くものを、<br>順番にご覧ください。</h1>
  <p class="t">回答すると、本人と上司にメールが届き、面談を記録し、ダッシュボードで経過を見られます。架空の会社のデータでお見せします。本人と上司に届く文章は、抜粋ではなく全文を載せています。</p>
  <ol class="flow">{flow}<li><a href="#full">届く文章の全文</a></li></ol>
</div></section>
{body}
{full}
<section class="note"><div class="wrap"><ul>
  <li>会社名・人物名・数値はすべて架空です。</li>
  <li>画面写真は要点を切り出しています。本人と上司に届く文章は、下の「届く文章の全文」にすべて載せています。</li>
  <li>スコアは1〜5点で、数字が大きいほど良い状態です。3.5以上が良好、2.5未満は注意のサインです。</li>
  <li>1問ごとの回答は、経営者・人事・上司にもお見せしません。</li>
</ul></div></section>
<section class="cta"><div class="wrap"><h2>全体を見ながら、お話ししませんか。</h2><p>御社の状況に合わせて、実際の流れをご案内します。</p><a class="btn" href="/reme/#contact">30分個別相談を予約する</a></div></section>
<footer>株式会社リミー</footer>
</body></html>
'''
out = ROOT / 'reme' / 'sample' / 'index.html'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding='utf-8')
print('wrote', out)

# -*- coding: utf-8 -*-
"""100nen の申込ページと約款ページを生成する。

  python3 _build/build_100nen_legal.py      （リポジトリ直下で）

約款の原本は ~/remenow-docs/hatarakikata-consul/04_約款_申込書.md の「第1部」と「第3部」。
約款を直すときは原本の md を直してから、これを実行する（HTML を直接直さない）。
申込の送り先は shinomiho-line Worker の /apply（~/belong-diagnosis/reme-brand-2026-09/line-worker/src/apply.js）。

3か月モニター（2026-10-10 追加。知人1名向けの特別条件。減らす＆整える 月2回×3か月＝全6回・合計9,900円税込。
原本の「第4部」＝モニター専用の独立した約款、「第5部」＝その特商法表記）：
  100nen/apply/<MONTHLY_SLUG>/  … 申込（約款に同意 → Worker の /apply/monthly → Stripe のカード入力画面へ）
  100nen/terms/<MONTHLY_SLUG>/  … 3か月モニター ご利用約款（第4部だけ。第1部は載せない）＋ PDF
  どちらも noindex。どこからもリンクしない。URL は推測できない名前にし、本人にだけ直接渡す。
  名前を変えたら Worker（apply.js の MONTHLY.page / termsUrl / pdf）も合わせる。
"""
import html
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.environ.get('YAKKAN_SRC') or os.path.expanduser('~/remenow-docs/hatarakikata-consul/04_約款_申込書.md')
API = 'https://shinomiho-line.remeops.workers.dev'
TERMS_VERSION = '2026-12-02'  # 2026-12-02 値上げ（165,000／330,000／660,000円）・面談1回60分。 2026-11-07 コース名を変更。 2026-10-24 モニター料金を廃止（2026-10-10 銀行振込・8日以内の全額返金を追加）
MONTHLY_TERMS_VERSION = '2026-10-10'
MONTHLY_SLUG = 'm3-7hx2q'  # 他の人に見せない専用ページの名前（apply/ と terms/ の下）
# 契約成立のときに Worker がメールに添付する PDF（3か月モニター ご利用約款）。名前に版を入れる。Worker の MONTHLY.pdf と合わせる
MONTHLY_PDF = f'100nen/terms/{MONTHLY_SLUG}/yakkan_3month_{MONTHLY_TERMS_VERSION}.pdf'
# 通常コースの約款 PDF（入金確認のメール＝スターターキットに「同意いただいた約款の写し」として添付。2026-10-10 社長）。Worker の REGULAR_TERMS.pdf と合わせる
REGULAR_PDF = f'100nen/terms/yakkan_{TERMS_VERSION}.pdf'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


def section(src, title):
    m = re.search(r'^## ' + re.escape(title) + r'.*?$(.*?)(?=^## |\Z)', src, re.S | re.M)
    if not m:
        sys.exit(f'原本に「{title}」がありません')
    return m.group(1)


def inline(s):
    s = html.escape(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(https://[^\s）)<]+)', r'<a href="\1">\1</a>', s)
    return s


def md_to_html(md):
    """この約款に出てくる書き方（### 見出し、1. 番号、- 箇条、表、段落）だけを扱う。"""
    out, lines, i = [], md.strip('\n').split('\n'), 0
    while i < len(lines):
        l = lines[i]
        if not l.strip() or l.strip() == '---':
            i += 1
            continue
        if l.startswith('### '):
            out.append(f'<h2>{inline(l[4:])}</h2>')
            i += 1
        elif l.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([c.strip() for c in lines[i].strip('|').split('|')])
                i += 1
            head, body = rows[0], [r for r in rows[2:]]
            t = '<div class="tbl"><table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in head) + '</tr></thead><tbody>'
            t += ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in body)
            out.append(t + '</tbody></table></div>')
        elif re.match(r'^\d+\. ', l):
            start = int(l.split('.')[0])  # 表をはさんで続く番号（第2条の3項など）を振り直さない
            items = []
            while i < len(lines) and (re.match(r'^\d+\. ', lines[i]) or lines[i].startswith('   ')):
                cur = lines[i]
                if re.match(r'^\d+\. ', cur):
                    items.append([re.sub(r'^\d+\. ', '', cur), []])
                elif cur.strip().startswith('- '):
                    items[-1][1].append(cur.strip()[2:])
                else:
                    items[-1][0] += '<br>' + cur.strip()
                i += 1
            li = ''
            for text, subs in items:
                sub = '<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in subs) + '</ul>' if subs else ''
                li += f'<li>{inline(text).replace("&lt;br&gt;", "<br>")}{sub}</li>'
            out.append(f'<ol start="{start}">{li}</ol>' if start != 1 else f'<ol>{li}</ol>')
        elif l.startswith('- '):
            items = []
            while i < len(lines) and lines[i].startswith('- '):
                items.append(lines[i][2:])
                i += 1
            out.append('<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + '</ul>')
        else:
            out.append(f'<p>{inline(l)}</p>')
            i += 1
    return '\n'.join(out)


STYLE = '''
:root{--paper:#F6F1E8;--paper-deep:#EFE8DA;--navy:#1F3A6D;--navy-deep:#14284F;--gold:#C4A15A;--ink:#2B3140;--ink-soft:#4E556A;--ink-mute:#7C8393;--line:#DCD4C4;--white:#FFFDF9;--err:#A3261E;
--serif:"Noto Serif JP","Hiragino Mincho ProN","Yu Mincho",serif;--sans:"Noto Sans JP","Hiragino Sans","Hiragino Kaku Gothic ProN",Meiryo,system-ui,sans-serif}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.9;letter-spacing:.03em;-webkit-font-smoothing:antialiased;font-feature-settings:"palt" 1}
a{color:var(--navy)}
.wrap{max-width:720px;margin:0 auto;padding:0 20px}
header.top{padding:40px 0 8px}
.eyebrow{font-family:var(--serif);font-size:13px;letter-spacing:.14em;color:var(--gold);margin:0}
h1{font-family:var(--serif);font-size:26px;line-height:1.6;color:var(--navy);margin:6px 0 10px;font-weight:600}
.lead{color:var(--ink-soft);margin:0 0 8px}
main{padding:8px 0 64px}
h2{font-family:var(--serif);font-size:18px;color:var(--navy);margin:34px 0 10px;font-weight:600;line-height:1.6}
p{margin:0 0 12px}
ol,ul{margin:0 0 12px;padding-left:1.4em}
li{margin:0 0 6px}
.tbl{overflow-x:auto;margin:6px 0 16px}
table{border-collapse:collapse;width:100%;min-width:520px;background:var(--white);font-size:14px}
th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
th{background:var(--paper-deep);font-weight:500}
.card{background:var(--white);border:1px solid var(--line);border-radius:14px;padding:22px 20px;margin:0 0 18px}
footer{border-top:1px solid var(--line);padding:26px 0 40px;font-size:13px;color:var(--ink-mute)}
footer .links a{margin-right:14px}
@media print{body{background:#fff;font-size:12px;line-height:1.7}.wrap{max-width:none;padding:0}header.top{padding:0 0 4px}h1{font-size:20px}h2{font-size:14px;margin:18px 0 6px;break-after:avoid}a{color:inherit;text-decoration:none}footer{margin-top:20px}table{min-width:0;font-size:11px}}
'''

def foot(sec='..', terms='terms/', apply='apply/'):
    """sec は 100nen/ への相対パス。月額モニターのページは約款・特商法の先も月額用にする。"""
    return f'''<footer><div class="wrap"><p>© <a href="https://remenow.tokyo/">株式会社リミー</a>（代表取締役 四戸美穂）</p>
<p class="links"><a href="{sec}/">事業の続け方</a><a href="{sec}/{terms}">ご利用約款</a><a href="{sec}/../privacy.html">プライバシーポリシー</a><a href="{sec}/{apply}#tokusho">特定商取引法に基づく表記</a></p></div></footer>'''


FOOT = foot()


def page(title, desc, body, extra_style='', script='', sec='..', footer=None):
    FOOT = footer or foot(sec)
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="format-detection" content="telephone=no">
<meta name="robots" content="noindex">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" type="image/png" href="{sec}/../favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@400;600&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>{STYLE}{extra_style}</style>
</head>
<body>
{body}
{FOOT}
{script}
</body>
</html>
'''


def build_terms(src):
    body_md = section(src, '第1部')
    body = md_to_html(body_md)
    return page('ご利用約款｜人生100年時代の、事業の続け方',
                '個別コンサルティング「人生100年時代の、事業の続け方」のご利用約款。',
                f'''<header class="top"><div class="wrap"><p class="eyebrow">TERMS</p>
<h1>ご利用約款</h1><p class="lead">個別コンサルティング「人生100年時代の、事業の続け方」（株式会社リミー）</p></div></header>
<main><div class="wrap legal">{body}</div></main>''')


APPLY_STYLE = '''
form .row{margin:0 0 18px}
label.lb{display:block;font-weight:500;margin:0 0 6px}
.req{font-size:11px;color:var(--white);background:var(--navy);border-radius:4px;padding:1px 6px;margin-left:6px;vertical-align:2px}
.opt{font-size:11px;color:var(--ink-mute);margin-left:6px}
input[type=text],input[type=email],input[type=tel],textarea,select{width:100%;font:inherit;font-size:16px;padding:11px 12px;border:1px solid var(--line);border-radius:10px;background:var(--white);color:var(--ink)}
textarea{min-height:110px;resize:vertical}
input:focus,textarea:focus,select:focus{outline:2px solid var(--gold);outline-offset:1px}
.hint{font-size:13px;color:var(--ink-mute);margin:4px 0 0}
.choices{display:grid;gap:10px}
.choice{display:flex;gap:12px;align-items:flex-start;background:var(--white);border:1px solid var(--line);border-radius:12px;padding:14px 14px;cursor:pointer}
.choice input{margin-top:6px;flex:none;width:18px;height:18px;accent-color:var(--navy)}
.choice .t{font-family:var(--serif);font-weight:600;color:var(--navy)}
.choice .d{font-size:14px;color:var(--ink-soft);line-height:1.7}
.choice .p{font-size:15px;margin-top:2px}
.choice.off{opacity:.5;cursor:not-allowed}
.agree{display:flex;gap:10px;align-items:flex-start;background:var(--paper-deep);border-radius:12px;padding:14px}
.agree input{margin-top:6px;width:18px;height:18px;accent-color:var(--navy);flex:none}
.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
button.go{display:block;width:100%;font-family:var(--serif);font-size:17px;font-weight:600;letter-spacing:.1em;color:var(--white);background:var(--navy);border:0;border-radius:999px;padding:16px;cursor:pointer}
button.go:disabled{opacity:.5;cursor:default}
.msg{margin:12px 0 0;color:var(--err);font-weight:500}
.done h2{margin-top:0}
.sum{font-size:15px}
.sum dt{color:var(--ink-mute);font-size:13px;margin-top:8px}
.sum dd{margin:0}
.flow li{margin-bottom:8px}
'''


def build_apply(src):
    tok = md_to_html(section(src, '第3部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">APPLICATION</p>
<h1>お申込み</h1><p class="lead">個別コンサルティング「人生100年時代の、事業の続け方」</p></div></header>
<main><div class="wrap">

<div id="formbox">
<div class="card">
<p style="margin:0">お支払いは、クレジットカード（一括、または2〜12回の分割。分割の手数料はかかりません）か、銀行振込（一括または3回の分割）から選べます。<strong>カードは、申し込むとそのままお支払い画面に進みます。銀行振込は、振込先・金額・期限を控えのメールでお送りします。</strong>最初のお支払いを確認した時点でご契約が成り立ち、スターターキット（公式LINE・初回面談の予約・プロンプトライブラリー）をメールでお送りします。</p>
</div>

<form id="f" novalidate>
<div class="row"><span class="lb">コース<span class="req">必須</span></span>
<div class="choices">
<label class="choice"><input type="radio" name="course" value="herasu"><span><span class="t">事業戦略</span><span class="d"><br>3ヶ月・月1回60分（全3回）。叶えたい未来から逆算して、やめることとやることを決めます。決めたことは、事業戦略の1枚にします。</span><span class="p js-price" data-r="165,000" data-m="49,500"><br>165,000円（税込）</span></span></label>
<label class="choice"><input type="radio" name="course" value="totonoeru"><span><span class="t">事業戦略＋仕組み化（おすすめ）</span><span class="d"><br>3ヶ月・月2回60分（全6回）。事業戦略を決めて、残した仕事を型（手順書・定型文・マニュアル）にします。AIプロンプト「芯の20本」も、そのままお渡しします。</span><span class="p js-price" data-r="330,000" data-m="99,000"><br>330,000円（税込）</span></span></label>
<label class="choice"><input type="radio" name="course" value="tomaranai"><span><span class="t">事業戦略＋仕組み化＋AIに渡す</span><span class="d"><br>6ヶ月・月2回60分（全12回）。事業戦略を決めて、型にして、人とAIに渡します。あなたの事業用に「めんどくさがり屋さんのCS」（申込から入金・顧客管理・面談のあとまで回る仕組み）を一緒に作ります。AIプロンプト「全部」（更新1年）も、そのままお渡しします。SoloCast と私のAIエージェントも使えます。</span><span class="p js-price" data-r="660,000" data-m="198,000"><br>660,000円（税込）</span></span></label>
</div>
<p class="hint">どのコースにも、LINEでのご質問（回数の制限なし）、毎回の議事録（宿題・次回つき）、e-learning（AIプロンプトと動画のプロンプトライブラリー。コースに合わせたページ）、受講生用グループチャットが付きます。AI に仕事を渡すところは「事業戦略＋仕組み化＋AIに渡す」の内容です。</p>
</div>

<input type="hidden" name="price_type" value="regular">

<div class="row"><span class="lb">お支払い方法<span class="req">必須</span></span>
<div class="choices">
<label class="choice"><input type="radio" name="pay" value="card" checked><span><span class="t">クレジットカード</span><span class="d"><br>申し込むと、そのままお支払い画面に進みます。一括のほか、2〜12回の分割も選べます（毎月同じカードから自動・手数料なし）。</span></span></label>
<div id="cardN" style="margin:4px 0 8px 30px">
<label class="lb" for="n" style="font-size:14px">カードのお支払い回数</label>
<select id="n" name="n" style="width:100%;font-size:16px;padding:10px;border:1px solid var(--line, #d9d4c7);border-radius:8px;background:#fff"></select>
<label id="splitAgree" hidden style="display:flex;gap:8px;align-items:flex-start;margin-top:8px;font-size:14px;line-height:1.6"><input type="checkbox" id="agreeSplit" style="width:18px;height:18px;margin-top:3px;flex:none;accent-color:var(--navy)"> <span>分割払いは、毎月同じカードから自動でお支払いいただくことを確認しました（選んだ回数が終わると自動で止まります。途中で解約したときの扱いはご利用約款 第6条のとおり）</span></label>
</div>
<label class="choice"><input type="radio" name="pay" value="once"><span><span class="t">銀行振込（一括）</span><span class="d"><br>「お振込みのご案内」から7日以内に全額。振込手数料はご負担ください。</span></span></label>
<label class="choice"><input type="radio" name="pay" value="split"><span><span class="t">銀行振込（3回の分割）</span><span class="d"><br>料金の3分の1ずつ。1回目は「お振込みのご案内」から7日以内、2回目・3回目はその1か月後・2か月後。振込手数料はご負担ください。</span></span></label>
</div>
<p class="hint">銀行振込の振込名義は、お申込みのお名前（カタカナ）と同じにしてください。口座の明細には振込名義しか出ないため、お名前で照らし合わせてご入金を確認します。</p></div>

<div class="row"><label class="lb" for="name">お名前<span class="req">必須</span></label><input type="text" id="name" name="name" autocomplete="name"></div>
<div class="row"><label class="lb" for="kana">ふりがな<span class="req">必須</span></label><input type="text" id="kana" name="kana"></div>
<div class="row"><label class="lb" for="biz">屋号・事業の内容<span class="opt">任意</span></label><input type="text" id="biz" name="biz" placeholder="例：〇〇サロン（エステ）"></div>
<div class="row"><label class="lb" for="email">メールアドレス<span class="req">必須</span></label><input type="email" id="email" name="email" autocomplete="email"><p class="hint">請求書（またはお振込みのご案内）と領収書をお送りします。</p></div>
<div class="row"><label class="lb" for="phone">電話番号<span class="req">必須</span></label><input type="tel" id="phone" name="phone" autocomplete="tel"></div>
<div class="row"><label class="lb" for="zip">郵便番号<span class="req">必須</span></label><input type="text" id="zip" name="zip" autocomplete="postal-code" inputmode="numeric" placeholder="例：170-0013"></div>
<div class="row"><label class="lb" for="address">ご住所<span class="req">必須</span></label><input type="text" id="address" name="address" autocomplete="street-address"></div>
<div class="row"><label class="lb" for="line">LINE の表示名<span class="req">必須</span></label><input type="text" id="line" name="line" placeholder="例：ちずこ"><p class="hint">公式LINE「しのみほ」でのやりとりと、お申込みをつなぐために使います。LINE アプリの「ホーム」でいちばん上に出ている名前です。</p><label style="display:flex;gap:8px;align-items:flex-start;margin-top:6px;font-size:14px;line-height:1.6"><input type="checkbox" id="noLine" name="noLine" style="width:18px;height:18px;margin-top:3px;flex:none;accent-color:var(--navy)"> まだ公式LINE「しのみほ」に登録していない（申込のあとに登録します）</label></div>
<div class="row"><label class="lb" for="note">いちばん困っていること<span class="opt">任意</span></label><textarea id="note" name="note"></textarea></div>
<div class="hp" aria-hidden="true"><label>website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>

<div class="row"><label class="agree"><input type="checkbox" id="agree" name="agree"><span><a href="../terms/" target="_blank" rel="noopener">ご利用約款</a>（8日間のクーリングオフ：契約から8日以内は理由を問わず全額返金で解約できます。日程の変更は3日前まで、8日を過ぎてからの途中解約はまだ実施していない回数分をご返金）と<a href="../../privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>を読み、同意して申し込みます。</span></label></div>

<button class="go" type="submit" id="go">この内容で申し込む</button>
<p class="msg" id="msg" role="alert"></p>
</form>
</div>

<div id="done" class="card done" hidden>
<h2>お申込みを受け付けました</h2>
<p>ありがとうございます。</p>
<h3>これからの流れ</h3>
<ol>
<li class="pay-card"><strong>お支払い</strong>：カードのお支払いが済み、ご契約が成り立ちました（<a href="../terms/">ご利用約款</a> 第3条）。Stripe から領収書のメールが届きます</li>
<li class="pay-card"><strong>スターターキット</strong>：件名「【重要】スターターキット」のメールをお送りしました。公式LINE・初回面談の予約・プロンプトライブラリーの3つを、順番に進めてください（届いていなければ迷惑メールもご確認ください）</li>
<li class="pay-bank" hidden><strong>控えとお振込先</strong>：お振込先・金額・期限を、控えのメールでお送りしました（届いていなければ迷惑メールもご確認ください）</li>
<li class="pay-bank" hidden><strong>お振込み</strong>：お申込みから7日以内に<span class="pay-split" hidden>1回目を（2回目・3回目は1か月後・2か月後。期限の7日前にメールでご案内します）</span><span class="pay-once">全額を</span>お振込みください。<strong>振込名義はお申込みのお名前（カタカナ）と同じにしてください</strong>。口座の明細には振込名義しか出ないため、お名前で照らし合わせてご入金を確認します。別の名義で振り込む場合は、先にメールでお知らせください</li>
<li class="pay-bank" hidden><strong>ご契約成立とスターターキット</strong>：最初のご入金を確認した時点でご契約が成り立ち（<a href="../terms/">ご利用約款</a> 第3条）、スターターキット（公式LINE・初回面談の予約・プロンプトライブラリー）をメールでお送りします</li>
<li><strong>初回面談の予約</strong>：スターターキットの予約ページ（Googleカレンダー）から、まず1回目だけご予約ください。<strong>※予約の枠は1回60分です。1枠ご予約ください</strong></li>
<li><strong>公式LINE「しのみほ」への登録</strong>：いろいろな情報の共有と、個別のご連絡のために使います。下のボタンから、今のうちに友だち追加をお願いします。<strong>友だち追加のあと、この画面の受付番号をトークで1回送ってください</strong>（お申込みと LINE がつながります）</li>
<li><strong>面談</strong>：お申込みのコースの回数で進めます（1回60分・オンライン）</li>
</ol>
<p style="margin:14px 0 4px"><a href="https://lin.ee/qdIdyeF" target="_blank" rel="noopener" style="display:inline-block;background:#06C755;color:#fff;font-weight:700;padding:12px 20px;border-radius:10px;text-decoration:none">公式LINE「しのみほ」を友だち追加する</a></p>

<dl class="sum" id="sum"></dl>
<p class="hint">このページを保存しておくと、申込内容の控えになります。ご質問は公式LINE「しのみほ」か、miho.shinohe@remenow.com まで。</p>
</div>

<section id="tokusho" style="padding:40px 0 0">
<h2>特定商取引法に基づく表記</h2>
{tok}
</section>

</div></main>'''
    script = f'''<script>
(function(){{
  var API = new URLSearchParams(location.search).get("api") || "{API}";
  var f = document.getElementById('f'), msg = document.getElementById('msg'), go = document.getElementById('go');
  // カードのお支払いから戻ったとき（?paid=受付番号）・やめたとき（?canceled=1）
  var qs = new URLSearchParams(location.search);
  if (qs.get('paid') !== null) {{
    document.querySelectorAll('.pay-bank').forEach(function(el){{ el.hidden = true; }});
    document.getElementById('sum').innerHTML = qs.get('paid') ? '<dt>受付番号</dt><dd>' + qs.get('paid').replace(/[^0-9a-z-]/g, '') + '</dd>' : '';
    document.getElementById('formbox').hidden = true; document.getElementById('done').hidden = false;
  }} else if (qs.get('canceled')) {{
    msg.textContent = 'カードのお支払いは終わっていません。お手数ですが、もう一度お申し込みください。';
  }}
  // カードの分割（2〜12回）。端数は1回目にのせる（Worker と同じ計算）
  var nSel = document.getElementById('n'), cardN = document.getElementById('cardN'), splitAgree = document.getElementById('splitAgree');
  function yen(v){{ return v.toLocaleString('ja-JP') + '円'; }}
  function total(){{ var c = f.querySelector('input[name=course]:checked'); return c ? parseInt(c.closest('label').querySelector('.js-price').getAttribute('data-r').replace(/,/g, ''), 10) : 0; }}
  function fillN(){{
    var t = total(), cur = nSel.value || '1', h = '';
    for (var i = 1; i <= 12; i++) {{
      if (i === 1) {{ h += '<option value="1">1回（一括）' + (t ? '　' + yen(t) : '') + '</option>'; continue; }}
      var each = Math.floor(t / i), first = t - each * (i - 1);
      h += '<option value="' + i + '">' + i + '回払い' + (t ? '　毎月 ' + yen(each) + (first > each ? '（1回目 ' + yen(first) + '）' : '') : '') + '</option>';
    }}
    nSel.innerHTML = h; nSel.value = cur;
  }}
  function showN(){{ var card = f.pay.value === 'card'; cardN.hidden = !card; splitAgree.hidden = !(card && nSel.value !== '1'); }}
  fillN(); showN();
  f.querySelectorAll('input[name=course]').forEach(function(el){{ el.addEventListener('change', fillN); }});
  f.querySelectorAll('input[name=pay]').forEach(function(el){{ el.addEventListener('change', showN); }});
  nSel.addEventListener('change', showN);
  var LABEL = {{course:'コース', name:'お名前', kana:'ふりがな', email:'メールアドレス', phone:'電話番号', zip:'郵便番号', address:'ご住所'}};
  f.addEventListener('submit', function(e){{
    e.preventDefault(); msg.textContent = '';
    var d = {{}}; ['name','kana','biz','email','phone','zip','address','line','note','website'].forEach(function(k){{ d[k] = f[k].value.trim(); }}); d.noLine = document.getElementById('noLine').checked;
    d.course = f.course.value; d.price_type = f.price_type.value; d.pay = f.pay.value; d.agree = document.getElementById('agree').checked;
    d.n = d.pay === 'card' ? parseInt(nSel.value, 10) || 1 : 1; d.agreeSplit = document.getElementById('agreeSplit').checked;
    for (var k in LABEL) {{ if (!d[k]) {{ msg.textContent = '「' + LABEL[k] + '」を入力してください。'; return; }} }}
    if (!d.line && !d.noLine) {{ msg.textContent = '「LINE の表示名」を入れてください。まだ公式LINEに登録していない方は「まだ登録していない」にチェックを入れてください。'; return; }}
    if (d.n > 1 && !d.agreeSplit) {{ msg.textContent = 'カードの分割払いの確認にチェックを入れてください。'; return; }}
    if (!d.agree) {{ msg.textContent = 'ご利用約款とプライバシーポリシーへの同意にチェックを入れてください。'; return; }}
    go.disabled = true; go.textContent = '送信しています…';
    fetch(API + '/apply', {{ method:'POST', headers:{{'Content-Type':'application/json'}}, body: JSON.stringify(d) }})
      .then(function(r){{ return r.json().then(function(j){{ return {{ok:r.ok, j:j}}; }}); }})
      .then(function(x){{
        if (!x.ok || !x.j.ok) throw new Error(x.j.error || '送信できませんでした');
        if (x.j.checkoutUrl) {{ go.textContent = 'お支払い画面に移ります…'; location.href = x.j.checkoutUrl; return; }}
        var c = f.querySelector('input[name=course]:checked').closest('label').querySelector('.t').textContent;
        var price = f.querySelector('input[name=course]:checked').closest('label').querySelector('.js-price').textContent.trim();
        var rows = [['受付番号', x.j.id], ['コース', c], ['料金', price], ['お支払い方法', {{card:'クレジットカード', once:'銀行振込（一括）', split:'銀行振込（3回の分割）'}}[d.pay]], ['お名前', d.name], ['メールアドレス', d.email]];
        document.getElementById('sum').innerHTML = rows.map(function(r){{ return '<dt>' + r[0] + '</dt><dd>' + r[1].replace(/[&<>"]/g, function(ch){{ return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[ch]; }}) + '</dd>'; }}).join('');
        var bank = d.pay !== 'card';
        document.querySelectorAll('.pay-card').forEach(function(el){{ el.hidden = bank; }});
        document.querySelectorAll('.pay-bank').forEach(function(el){{ el.hidden = !bank; }});
        document.querySelectorAll('.pay-split').forEach(function(el){{ el.hidden = d.pay !== 'split'; }});
        document.querySelectorAll('.pay-once').forEach(function(el){{ el.hidden = d.pay === 'split'; }});
        document.getElementById('formbox').hidden = true; document.getElementById('done').hidden = false; window.scrollTo(0, 0);
      }})
      .catch(function(err){{ msg.textContent = err.message + '　うまくいかないときは、公式LINE「しのみほ」でお知らせください。'; go.disabled = false; go.textContent = 'この内容で申し込む'; }});
  }});
}})();
</script>'''
    return page('お申込み｜人生100年時代の、事業の続け方',
                '個別コンサルティング「人生100年時代の、事業の続け方」のお申込みページ。',
                body, APPLY_STYLE, script)


MONTHLY_SEC = '../..'
MONTHLY_FOOT = foot(MONTHLY_SEC, f'terms/{MONTHLY_SLUG}/', f'apply/{MONTHLY_SLUG}/')


def build_terms_monthly(src):
    # 第4部だけ。先頭の「※」の注記（運用メモ）はページに出さない
    md = '\n'.join(l for l in section(src, '第4部').split('\n') if not l.startswith('※'))
    body = md_to_html(md)
    return page('3か月モニター ご利用約款｜人生100年時代の、事業の続け方',
                '個別コンサルティング「人生100年時代の、事業の続け方」3か月モニター（減らす＆整える）のご利用約款。',
                f'''<header class="top"><div class="wrap"><p class="eyebrow">TERMS</p>
<h1>3か月モニター ご利用約款</h1><p class="lead">個別コンサルティング「人生100年時代の、事業の続け方」　減らす＆整える／月2回×3か月＝全6回（株式会社リミー）</p></div></header>
<main><div class="wrap legal">{body}</div></main>''', sec=MONTHLY_SEC, footer=MONTHLY_FOOT)


def build_apply_monthly(src):
    tok = md_to_html(section(src, '第5部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">APPLICATION</p>
<h1>お申込み（3か月モニター）</h1><p class="lead">個別コンサルティング「人生100年時代の、事業の続け方」　減らす＆整える／全6回</p></div></header>
<main><div class="wrap">

<div id="formbox">
<div class="card">
<p class="eyebrow" style="margin:0 0 4px">PLAN</p>
<p style="margin:0 0 6px"><strong style="font-family:var(--serif);color:var(--navy);font-size:18px">3か月モニター（減らす＆整える）</strong></p>
<p style="margin:0 0 10px"><strong style="font-size:20px;color:var(--navy)">9,900円</strong><span style="color:var(--ink-soft)">（税込）　銀行振込で、一括か 3,300円×3回</span></p>
<ul style="margin:0 0 10px">
<li>面談はオンライン（Zoom 等）で、<strong>月2回×3か月＝全6回</strong>・1回90分。減らすものを一緒に決め、残した仕事を型にします。</li>
<li>LINE でのご質問（回数の制限なし）、毎回のトリセツ、手順書・トリセツAI が付きます。</li>
<li>お支払いは銀行振込（振込手数料はご負担ください）。お申込みのあと、申込内容の控え・お振込先・ご利用約款の PDF がメールで届きます。<strong>お申込みから7日以内</strong>に最初のお振込み（一括なら全額、分割なら1回目）をお願いします。入金を確認した時点でご契約が成り立ち、その旨をメールでお知らせします。</li>
<li>分割の2回目・3回目は、開始日の1か月後・2か月後が期限です。期限の7日前までにメールでご案内します。</li>
<li>3か月で6回を終えられなかったときは、ご相談のうえ、そのあとに残りの回を行えます（追加の料金なし）。ただし<strong>6回を行う期限は、開始日から6か月</strong>です。</li>
<li>3か月のご契約です。<strong>ご契約の日から8日以内</strong>なら、理由を問わず解約でき、全額お返しします（LINE かメールでひと言）。それを過ぎると、途中での解約・返金はできません。</li>

</ul>
<p class="hint" style="margin:0">このページは、ご案内した方だけにお渡ししています。</p>
</div>

<form id="f" novalidate>
<div class="row"><span class="lb">お支払い方法<span class="req">必須</span></span>
<div class="choices">
<label class="choice"><input type="radio" name="pay" value="once"><span><span class="t">一括</span><span class="d"><br>9,900円（税込）を、お申込みから7日以内にお振込み。</span></span></label>
<label class="choice"><input type="radio" name="pay" value="monthly"><span><span class="t">分割（3回）</span><span class="d"><br>3,300円（税込）× 3回。1回目はお申込みから7日以内、2回目・3回目は開始日の1か月後・2か月後まで（メールでご案内します）。</span></span></label>
</div></div>
<div class="row"><label class="lb" for="name">お名前<span class="req">必須</span></label><input type="text" id="name" name="name" autocomplete="name"></div>
<div class="row"><label class="lb" for="kana">ふりがな<span class="req">必須</span></label><input type="text" id="kana" name="kana"></div>
<div class="row"><label class="lb" for="biz">屋号・事業の内容<span class="opt">任意</span></label><input type="text" id="biz" name="biz" placeholder="例：〇〇サロン（エステ）"></div>
<div class="row"><label class="lb" for="email">メールアドレス<span class="req">必須</span></label><input type="email" id="email" name="email" autocomplete="email"><p class="hint">申込内容の控え・お振込先・約款の PDF をお送りします。</p></div>
<div class="row"><label class="lb" for="phone">電話番号<span class="req">必須</span></label><input type="tel" id="phone" name="phone" autocomplete="tel"></div>
<div class="row"><label class="lb" for="zip">郵便番号<span class="req">必須</span></label><input type="text" id="zip" name="zip" autocomplete="postal-code" inputmode="numeric" placeholder="例：170-0013"></div>
<div class="row"><label class="lb" for="address">ご住所<span class="req">必須</span></label><input type="text" id="address" name="address" autocomplete="street-address"></div>
<div class="row"><label class="lb" for="line">LINE の表示名<span class="req">必須</span></label><input type="text" id="line" name="line" placeholder="例：ちずこ"><p class="hint">公式LINE「しのみほ」でのやりとりと、お申込みをつなぐために使います。LINE アプリの「ホーム」でいちばん上に出ている名前です。</p><label style="display:flex;gap:8px;align-items:flex-start;margin-top:6px;font-size:14px;line-height:1.6"><input type="checkbox" id="noLine" name="noLine" style="width:18px;height:18px;margin-top:3px;flex:none;accent-color:var(--navy)"> まだ公式LINE「しのみほ」に登録していない（申込のあとに登録します）</label></div>
<div class="row"><label class="lb" for="start">初回のご希望<span class="opt">任意</span></label><input type="text" id="start" name="start" placeholder="例：10月の後半、平日の午前"></div>
<div class="row"><label class="lb" for="note">いちばん困っていること<span class="opt">任意</span></label><textarea id="note" name="note"></textarea></div>
<div class="hp" aria-hidden="true"><label>website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>

<div class="row"><label class="agree"><input type="checkbox" id="agree" name="agree"><span><a href="../../terms/{MONTHLY_SLUG}/" target="_blank" rel="noopener">3か月モニター ご利用約款</a>（合計9,900円税込・銀行振込で一括か3,300円×3回・6回の期限は開始から6か月・解約は契約の日から8日以内のみ全額返金・面談の日程変更は3日前まで）と<a href="../../../privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>を読み、同意して申し込みます。</span></label></div>

<button class="go" type="submit" id="go">同意して申し込む</button>
<p class="msg" id="msg" role="alert"></p>
<p class="hint" style="margin-top:10px">ボタンを押すと、申込内容の控えとお振込先がメールで届きます。</p>
</form>
</div>

<div id="done" class="card done" hidden>
<h2>お申込みを受け付けました</h2>
<p>ありがとうございます。申込内容の控え・お振込先・ご利用約款の PDF を、ご登録のメールにお送りしました（届いていなければ迷惑メールもご確認ください）。</p>
<h3>これからの流れ</h3>
<ol>
<li><strong>お振込み</strong>：お申込みから7日以内に、最初のお振込みをお願いします（振込先はメールに記載）。<strong>振込名義はお申込みのお名前（カタカナ）と同じにしてください</strong>。口座の明細には振込名義しか出ないため、お名前で照らし合わせてご入金を確認します。別の名義（ご家族・屋号・会社名など）で振り込む場合は、先にメールでお知らせください</li>
<li><strong>ご契約成立</strong>：入金を確認した時点でご契約が成り立ち（<a href="../../terms/{MONTHLY_SLUG}/">3か月モニター ご利用約款</a> 第4条）、メールでお知らせします</li>
<li><strong>初回面談の予約</strong>：ご契約成立のメールに届く予約ページ（Googleカレンダー）から、ご予約をお入れください。<strong>※予約の枠は30分単位です。1回90分なので、続けて3枠ご予約ください</strong></li>
<li><strong>公式LINE「しのみほ」への登録</strong>：いろいろな情報の共有と、個別のご連絡のために使います。下のボタンから、今のうちに友だち追加をお願いします。<strong>友だち追加のあと、この画面の受付番号をトークで1回送ってください</strong>（お申込みと LINE がつながります）</li>
<li><strong>面談</strong>：月2回×3か月＝全6回（1回90分・オンライン）。6回の期限は開始から6か月</li>
</ol>
<p style="margin:14px 0 4px"><a href="https://lin.ee/qdIdyeF" target="_blank" rel="noopener" style="display:inline-block;background:#06C755;color:#fff;font-weight:700;padding:12px 20px;border-radius:10px;text-decoration:none">公式LINE「しのみほ」を友だち追加する</a></p>

<dl class="sum" id="sum"></dl>
<p class="hint">このページを保存しておくと、申込内容の控えになります。ご質問は公式LINE「しのみほ」か、miho.shinohe@remenow.com まで。</p>
</div>

<section id="tokusho" style="padding:40px 0 0">
<h2>特定商取引法に基づく表記</h2>
{tok}
</section>

</div></main>'''
    script = f'''<script>
(function(){{
  var q = new URLSearchParams(location.search);
  var API = q.get("api") || "{API}";
  var f = document.getElementById('f'), msg = document.getElementById('msg'), go = document.getElementById('go');
  function esc(x){{ return String(x).replace(/[&<>"]/g, function(ch){{ return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[ch]; }}); }}
  var LABEL = {{pay:'お支払い方法', name:'お名前', kana:'ふりがな', email:'メールアドレス', phone:'電話番号', zip:'郵便番号', address:'ご住所'}};
  f.addEventListener('submit', function(e){{
    e.preventDefault(); msg.textContent = '';
    var d = {{}}; ['name','kana','biz','email','phone','zip','address','line','start','note','website'].forEach(function(k){{ d[k] = f[k].value.trim(); }}); d.noLine = document.getElementById('noLine').checked;
    d.pay = f.pay.value; d.agree = document.getElementById('agree').checked;
    for (var k in LABEL) {{ if (!d[k]) {{ msg.textContent = '「' + LABEL[k] + '」を' + (k === 'pay' ? '選んで' : '入力して') + 'ください。'; return; }} }}
    if (!d.line && !d.noLine) {{ msg.textContent = '「LINE の表示名」を入れてください。まだ公式LINEに登録していない方は「まだ登録していない」にチェックを入れてください。'; return; }}
    if (!d.agree) {{ msg.textContent = 'ご利用約款・特約とプライバシーポリシーへの同意にチェックを入れてください。'; return; }}
    go.disabled = true; go.textContent = '送信しています…';
    fetch(API + '/apply/monthly', {{ method:'POST', headers:{{'Content-Type':'application/json'}}, body: JSON.stringify(d) }})
      .then(function(r){{ return r.json().then(function(j){{ return {{ok:r.ok, j:j}}; }}); }})
      .then(function(x){{
        if (!x.ok || !x.j.ok) throw new Error(x.j.error || '送信できませんでした');
        var rows = [['受付番号', x.j.id], ['プラン', '3か月モニター（減らす＆整える）月2回×3か月＝全6回　合計 9,900円（税込）'], ['お支払い', d.pay === 'once' ? '一括 9,900円（お申込みから7日以内）' : '分割 3,300円×3回（1回目はお申込みから7日以内）'], ['お名前', d.name], ['メールアドレス', d.email]];
        document.getElementById('sum').innerHTML = rows.map(function(r){{ return '<dt>' + r[0] + '</dt><dd>' + esc(r[1]) + '</dd>'; }}).join('');
        document.getElementById('formbox').hidden = true; document.getElementById('done').hidden = false; window.scrollTo(0, 0);
      }})
      .catch(function(err){{ msg.textContent = err.message + '　うまくいかないときは、公式LINE「しのみほ」でお知らせください。'; go.disabled = false; go.textContent = '同意して申し込む'; }});
  }});
}})();
</script>'''
    return page('お申込み（3か月モニター）｜人生100年時代の、事業の続け方',
                '個別コンサルティング「人生100年時代の、事業の続け方」3か月モニターのお申込みページ。',
                body, APPLY_STYLE, script, sec=MONTHLY_SEC, footer=MONTHLY_FOOT)


def main():
    src = open(SRC, encoding='utf-8').read()
    for sub, content in (('terms', build_terms(src)), ('apply', build_apply(src)),
                         (f'terms/{MONTHLY_SLUG}', build_terms_monthly(src)), (f'apply/{MONTHLY_SLUG}', build_apply_monthly(src))):
        d = os.path.join(ROOT, '100nen', sub)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as fh:
            fh.write(content)
        print('生成:', f'100nen/{sub}/index.html')
    # 約款の PDF（3か月モニター・通常コース）。Chrome で印刷する（フォント込みで 1MB ほど）。版が同じなら作り直さない
    for sub, rel in ((os.path.join('terms', MONTHLY_SLUG), MONTHLY_PDF), ('terms', REGULAR_PDF)):
        src_html = os.path.join(ROOT, '100nen', sub, 'index.html')
        pdf = os.path.join(ROOT, rel)
        if os.path.exists(pdf):
            print('あり（同じ版なので作り直さない）:', rel)
        elif os.path.exists(CHROME):
            subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                            f'--print-to-pdf={pdf}', f'file://{src_html}'], check=True, capture_output=True)
            print('生成:', rel, os.path.getsize(pdf), 'bytes')
        else:
            print('Chrome が無いので PDF は作りません:', rel)


if __name__ == '__main__':
    main()

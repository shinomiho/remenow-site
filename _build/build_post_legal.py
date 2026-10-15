# -*- coding: utf-8 -*-
"""リミーPost の販売パートナー覚書・ご利用規約・申込ページを生成する（2026-10-15）。

  python3 _build/build_post_legal.py      （リポジトリ直下で）

原本は ~/remenow-docs/limee-post/06_販売パートナー覚書_ご利用規約.md（第1部＝覚書、第2部＝ご利用規約、第3部＝特商法）。
直すときは原本の md を直し、版（日付）を上げてから実行する。HTML を直接直さない。
受け口は shinomiho-line Worker の src/partner.js（版・URL・PDF の名前は POST と合わせる）。

  post/partner/<PARTNER_SLUG>/            … 覚書の全文＋同意して登録（パートナーにだけ渡す。どこからもリンクしない）
  post/partner/<PARTNER_SLUG>/oboegaki/   … 覚書だけ（PDF の元）
  post/terms/                             … お客さま向け ご利用規約（＋PDF）
  post/apply/                             … お客さまの申込（?ref=紹介コード）。いまは LP からリンクしない
  post/apply/thanks/                      … 決済のあと
すべて noindex。
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_100nen_legal import section, md_to_html, CHROME  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.expanduser('~/remenow-docs/limee-post/06_販売パートナー覚書_ご利用規約.md')
API = 'https://shinomiho-line.remeops.workers.dev'
PARTNER_SLUG = 'pt-r8w3k'
PARTNER_VERSION = '2026-10-15'
TERMS_VERSION = '2026-10-15'
PARTNER_PDF = f'post/partner/{PARTNER_SLUG}/oboegaki_{PARTNER_VERSION}.pdf'
TERMS_PDF = f'post/terms/kiyaku_{TERMS_VERSION}.pdf'

STYLE = '''
:root{--cream:#FFF8E7;--cream-2:#FFF1CC;--yellow:#FFC93C;--coral:#FF7A59;--ink:#1F2A44;--ink-soft:#4A5470;--mute:#7A8299;--white:#FFFFFF;--line:#F0DFAF;--err:#B3261E;
--round:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Hiragino Sans",sans-serif}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);font-family:var(--round);font-weight:500;font-size:16px;line-height:1.9;letter-spacing:.02em;-webkit-font-smoothing:antialiased;font-feature-settings:"palt" 1}
a{color:var(--ink)}
.wrap{max-width:720px;margin:0 auto;padding:0 16px}
header.top{padding:36px 0 6px}
.eyebrow{font-size:13px;font-weight:700;letter-spacing:.12em;color:var(--coral);margin:0}
h1{font-size:25px;line-height:1.5;margin:6px 0 10px;font-weight:900}
.lead{color:var(--ink-soft);margin:0 0 8px}
main{padding:8px 0 56px}
h2{font-size:18px;margin:30px 0 8px;font-weight:900;line-height:1.6}
h3{font-size:16px;margin:20px 0 6px}
p{margin:0 0 12px}
ol,ul{margin:0 0 12px;padding-left:1.4em}
li{margin:0 0 6px}
.tbl{overflow-x:auto;margin:6px 0 16px}
table{border-collapse:collapse;width:100%;min-width:520px;background:var(--white);font-size:14px}
th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
th{background:var(--cream-2);font-weight:700}
.card{background:var(--white);border:2px solid var(--line);border-radius:18px;padding:20px 18px;margin:0 0 18px}
.legal{background:var(--white);border:2px solid var(--line);border-radius:18px;padding:6px 18px 10px;max-height:460px;overflow-y:auto;font-size:15px}
.legal h2{font-size:16px;margin:20px 0 6px}
.key{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.key li{background:var(--cream-2);border-radius:12px;padding:10px 12px;margin:0}
.key b{color:var(--coral)}
form .row{margin:0 0 16px}
label.lb{display:block;font-weight:700;margin:0 0 6px}
.req{font-size:11px;color:#fff;background:var(--coral);border-radius:999px;padding:1px 8px;margin-left:6px;vertical-align:2px}
.opt{font-size:11px;color:var(--mute);margin-left:6px}
input[type=text],input[type=email],input[type=tel],textarea,select{width:100%;font:inherit;font-size:16px;padding:11px 12px;border:2px solid var(--line);border-radius:12px;background:var(--white);color:var(--ink)}
textarea{min-height:90px;resize:vertical}
input:focus,textarea:focus,select:focus{outline:3px solid var(--yellow);outline-offset:0}
.hint{font-size:13px;color:var(--mute);margin:4px 0 0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media (max-width:520px){.two{grid-template-columns:1fr}}
fieldset{border:2px dashed var(--line);border-radius:16px;padding:12px 14px 2px;margin:0 0 16px}
legend{font-weight:900;padding:0 6px}
.agree{display:flex;gap:10px;align-items:flex-start;background:var(--cream-2);border-radius:14px;padding:14px}
.agree input{margin-top:6px;width:20px;height:20px;accent-color:var(--coral);flex:none}
.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
button.go{display:block;width:100%;font:inherit;font-size:18px;font-weight:900;letter-spacing:.06em;color:#fff;background:var(--coral);border:0;border-radius:999px;padding:16px;cursor:pointer;box-shadow:0 4px 0 #D9573A}
button.go:disabled{opacity:.5;cursor:default}
.msg{margin:12px 0 0;color:var(--err);font-weight:700}
.link{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.link code{flex:1 1 260px;background:var(--cream-2);border-radius:10px;padding:10px 12px;font-size:14px;word-break:break-all}
.link button{font:inherit;font-weight:700;background:var(--ink);color:#fff;border:0;border-radius:999px;padding:10px 16px;cursor:pointer}
.price{font-size:15px}.price b{font-size:24px;font-weight:900}
.refbox{background:var(--cream-2);border-radius:12px;padding:10px 12px;margin:0 0 14px;font-weight:700}
footer{border-top:2px solid var(--line);padding:22px 0 36px;font-size:13px;color:var(--mute)}
footer a{margin-right:12px}
@media print{body{background:#fff;font-size:12px;line-height:1.7}.wrap{max-width:none;padding:0}header.top{padding:0 0 4px}h1{font-size:19px}h2{font-size:13.5px;margin:14px 0 4px;break-after:avoid}a{color:inherit;text-decoration:none}footer{display:none}table{min-width:0;font-size:11px}}
'''


def page(title, desc, body, script='', depth=2, footer=True):
    up = '../' * depth
    foot = f'''<footer><div class="wrap"><p>© <a href="https://remenow.tokyo/">株式会社リミー</a>（代表取締役 四戸美穂）</p>
<p><a href="{up}post/">リミーPost</a><a href="{up}post/terms/">ご利用規約</a><a href="{up}privacy.html">プライバシーポリシー</a></p></div></footer>''' if footer else ''
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="format-detection" content="telephone=no">
<meta name="robots" content="noindex">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" type="image/png" href="{up}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>{STYLE}</style>
</head>
<body>
{body}
{foot}
{script}
</body>
</html>
'''


COMMON_JS = '''
  var q = new URLSearchParams(location.search);
  var API = q.get("api") || "%s";
  function esc(x){ return String(x).replace(/[&<>"]/g, function(ch){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[ch]; }); }
  function post(path, d){
    return fetch(API + path, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(d) })
      .then(function(r){ return r.json().then(function(j){ if (!r.ok || !j.ok) throw new Error(j.error || '送信できませんでした'); return j; }); });
  }
''' % API


def build_partner(src):
    memo = md_to_html(section(src, '第1部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">PARTNER</p>
<h1>リミーPost<br>販売パートナー（モニター）の覚書</h1>
<p class="lead">モニターとして無料で使い、気に入ったら紹介・販売していただくときの約束ごとです。下の覚書を読んで、同意のうえご登録ください。</p></div></header>
<main><div class="wrap">
<div id="formbox">
<div class="card">
<p class="eyebrow" style="margin:0 0 8px">POINT</p>
<ul class="key">
<li>モニター中は、初期登録費用・月額とも<b>無料</b>。感想を教えてください</li>
<li>お客さまの申込は<b>あなた専用の紹介リンク</b>から。ご契約と代金の受け取りはリミー</li>
<li>お客さまの最初のお支払い（24,780円）の<b>50％＝12,390円</b>を、1人につき1回お支払い</li>
<li>支払いは、お客さまのお支払いを確認した月の<b>翌月末まで</b>に振込（手数料はリミー）</li>
<li>紹介したお客さまのサポートをお願いします。難しくないので、1か月ほどでお客さまは使いこなせる想定です</li>
<li>2か月目以降の月額は報酬の対象外（今後どうするかは、実績を見て決めたらお知らせ）</li>
</ul>
</div>

<h2>覚書の全文</h2>
<div class="legal">{memo}</div>
<p class="hint">PDF：<a href="oboegaki_{PARTNER_VERSION}.pdf" target="_blank" rel="noopener">覚書（{PARTNER_VERSION} 版）</a>。同意のあと、控えをメールでもお送りします。</p>

<h2>ご登録</h2>
<form id="f" novalidate>
<div class="two">
<div class="row"><label class="lb" for="name">お名前<span class="req">必須</span></label><input type="text" id="name" autocomplete="name"></div>
<div class="row"><label class="lb" for="kana">ふりがな<span class="req">必須</span></label><input type="text" id="kana"></div>
</div>
<div class="row"><label class="lb" for="email">メールアドレス<span class="req">必須</span></label><input type="email" id="email" autocomplete="email"><p class="hint">覚書の控え（PDF）と紹介リンクをお送りします。</p></div>
<div class="row"><label class="lb" for="phone">電話番号<span class="req">必須</span></label><input type="tel" id="phone" autocomplete="tel"></div>
<div class="row"><label class="lb" for="address">ご住所<span class="req">必須</span></label><input type="text" id="address" autocomplete="street-address" placeholder="郵便番号から"></div>
<div class="two">
<div class="row"><label class="lb" for="instagram">インスタのアカウント<span class="opt">任意</span></label><input type="text" id="instagram" placeholder="@から"></div>
<div class="row"><label class="lb" for="line">LINE の表示名<span class="opt">任意</span></label><input type="text" id="line"></div>
</div>
<fieldset><legend>報酬の振込先</legend>
<div class="two">
<div class="row"><label class="lb" for="bank">銀行名<span class="req">必須</span></label><input type="text" id="bank" placeholder="例：〇〇銀行"></div>
<div class="row"><label class="lb" for="branch">支店名<span class="req">必須</span></label><input type="text" id="branch"></div>
</div>
<div class="two">
<div class="row"><label class="lb" for="acctType">種類<span class="req">必須</span></label><select id="acctType"><option value="普通">普通</option><option value="当座">当座</option></select></div>
<div class="row"><label class="lb" for="acctNo">口座番号<span class="req">必須</span></label><input type="text" id="acctNo" inputmode="numeric"></div>
</div>
<div class="row"><label class="lb" for="holder">口座名義（カタカナ）<span class="req">必須</span></label><input type="text" id="holder"></div>
<div class="row"><label class="lb" for="invoiceNo">インボイスの登録番号<span class="opt">お持ちなら</span></label><input type="text" id="invoiceNo" placeholder="T から始まる13桁"></div>
</fieldset>
<div class="row"><label class="lb" for="note">ひとこと<span class="opt">任意</span></label><textarea id="note"></textarea></div>
<div class="hp" aria-hidden="true"><label>website<input type="text" id="website" tabindex="-1" autocomplete="off"></label></div>
<div class="row"><label class="agree"><input type="checkbox" id="agree"><span>上の「リミーPost 販売パートナー（モニター）に関する覚書」（{PARTNER_VERSION} 版）と<a href="../../../privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>を読み、同意します。</span></label></div>
<button class="go" type="submit" id="go">同意して登録する</button>
<p class="msg" id="msg" role="alert"></p>
</form>
</div>

<div id="done" class="card" hidden>
<h2 style="margin-top:0">ご登録ありがとうございます</h2>
<p>覚書の控え（PDF）と紹介リンクを、メールでお送りしました（届いていなければ迷惑メールもご確認ください）。</p>
<h3>あなた専用の紹介リンク</h3>
<div class="link"><code id="ref"></code><button type="button" id="copy">コピー</button></div>
<p class="hint">このリンクから申し込んだお客さまが、最初のお支払いを済ませると報酬の対象になります。</p>
<h3>次にやること</h3>
<ol>
<li>ご自身のリミーPost を設定する（<a href="../../guide/">はじめかたのマニュアル</a>）。モニター中は無料です</li>
<li>使ってみた感想を、しのみほに伝える</li>
<li>気に入ったら、紹介リンクで知り合いやお客さまに紹介する</li>
</ol>
</div>
</div></main>'''
    script = '''<script>
(function(){''' + COMMON_JS + '''
  var f = document.getElementById('f'), msg = document.getElementById('msg'), go = document.getElementById('go');
  var KEYS = ['name','kana','email','phone','address','instagram','line','bank','branch','acctType','acctNo','holder','invoiceNo','note','website'];
  var NEED = {name:'お名前', kana:'ふりがな', email:'メールアドレス', phone:'電話番号', address:'ご住所', bank:'銀行名', branch:'支店名', acctNo:'口座番号', holder:'口座名義'};
  f.addEventListener('submit', function(e){
    e.preventDefault(); msg.textContent = '';
    var d = {}; KEYS.forEach(function(k){ d[k] = document.getElementById(k).value.trim(); });
    d.agree = document.getElementById('agree').checked;
    for (var k in NEED) { if (!d[k]) { msg.textContent = '「' + NEED[k] + '」を入力してください。'; return; } }
    if (!d.agree) { msg.textContent = '覚書への同意にチェックを入れてください。'; return; }
    go.disabled = true; go.textContent = '送信しています…';
    post('/post/partner/join', d).then(function(j){
      document.getElementById('ref').textContent = j.link;
      document.getElementById('formbox').hidden = true; document.getElementById('done').hidden = false; window.scrollTo(0, 0);
    }).catch(function(err){ msg.textContent = err.message; go.disabled = false; go.textContent = '同意して登録する'; });
  });
  document.getElementById('copy').addEventListener('click', function(){
    var t = document.getElementById('ref').textContent;
    (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function(){ document.getElementById('copy').textContent = 'コピーしました'; }, function(){});
  });
})();
</script>'''
    return page('販売パートナーの覚書｜リミーPost', 'リミーPost 販売パートナー（モニター）に関する覚書と登録。', body, script, depth=3)


def build_memo_only(src):
    memo = md_to_html(section(src, '第1部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">MEMORANDUM ／ {PARTNER_VERSION} 版</p>
<h1>リミーPost 販売パートナー（モニター）に関する覚書</h1></div></header>
<main><div class="wrap">{memo}</div></main>'''
    return page('販売パートナーの覚書｜リミーPost', 'リミーPost 販売パートナー覚書', body, depth=4, footer=False)


def build_terms(src):
    terms = md_to_html(section(src, '第2部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">TERMS ／ {TERMS_VERSION} 版</p>
<h1>リミーPost ご利用規約</h1><p class="lead">株式会社リミー</p></div></header>
<main><div class="wrap">{terms}
<p class="hint" style="margin-top:20px">PDF：<a href="kiyaku_{TERMS_VERSION}.pdf">ご利用規約（{TERMS_VERSION} 版）</a></p></div></main>'''
    return page('ご利用規約｜リミーPost', 'リミーPost のご利用規約。', body, depth=2)


def build_apply(src):
    tok = md_to_html(section(src, '第3部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">APPLICATION</p>
<h1>リミーPost のお申込み</h1><p class="lead">話すだけで、あなたの言葉が毎週インスタに。（<a href="../">リミーPost とは</a>）</p></div></header>
<main><div class="wrap">
<div id="refbox" class="refbox" hidden></div>
<div class="card">
<p class="price">初期登録費用 <b>19,800円</b>（税込）<br>月額 <b>4,980円</b>（税込）</p>
<ul>
<li>お申込みのときに、初期登録費用と1か月目の月額をカードでお支払いいただきます。2か月目からは毎月同じ日に自動で引き落とし</li>
<li>お支払いのあと、すぐに「はじめかた」のご案内がメールで届きます（最初の設定だけパソコンで）</li>
<li>仕組みはあなたの Google の中で動きます。Google・Make・Instagram などはご自身のアカウントで（この使い方なら無料の範囲の見込み）</li>
<li>月額はいつでも解約できます（その月の末日までのお知らせで、翌月分から止めます）。初期登録費用とお支払い済みの月額は返金できません</li>
</ul>
</div>
<form id="f" novalidate>
<div class="two">
<div class="row"><label class="lb" for="name">お名前<span class="req">必須</span></label><input type="text" id="name" autocomplete="name"></div>
<div class="row"><label class="lb" for="kana">ふりがな<span class="req">必須</span></label><input type="text" id="kana"></div>
</div>
<div class="row"><label class="lb" for="email">メールアドレス<span class="req">必須</span></label><input type="email" id="email" autocomplete="email"><p class="hint">はじめかたのご案内と、ご利用規約の写し（PDF）をお送りします。</p></div>
<div class="row"><label class="lb" for="phone">電話番号<span class="req">必須</span></label><input type="tel" id="phone" autocomplete="tel"></div>
<div class="row"><label class="lb" for="instagram">インスタのアカウント<span class="opt">任意</span></label><input type="text" id="instagram" placeholder="@から"></div>
<div class="row" id="refRow"><label class="lb" for="referrer">ご紹介者<span class="opt">いれば</span></label><input type="text" id="referrer" placeholder="紹介してくれた方のお名前"></div>
<div class="row"><label class="lb" for="note">ひとこと<span class="opt">任意</span></label><textarea id="note" placeholder="どんなお仕事か、インスタで伝えたいことなど"></textarea></div>
<div class="hp" aria-hidden="true"><label>website<input type="text" id="website" tabindex="-1" autocomplete="off"></label></div>
<div class="row"><label class="agree"><input type="checkbox" id="agree"><span><a href="../terms/" target="_blank" rel="noopener">リミーPost ご利用規約</a>（初期19,800円・月額4,980円 税込・月額はいつでも解約可・初期費用とお支払い済みの月額は返金なし）と<a href="../../privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>を読み、同意して申し込みます。</span></label></div>
<button class="go" type="submit" id="go">同意して、お支払いへ進む</button>
<p class="msg" id="msg" role="alert"></p>
<p class="hint" style="margin-top:10px">ボタンを押すと、カードのお支払い画面（Stripe）が開きます。</p>
</form>
<section id="tokusho" style="padding:36px 0 0">
<h2>特定商取引法に基づく表記</h2>
{tok}
</section>
</div></main>'''
    script = '''<script>
(function(){''' + COMMON_JS + '''
  var ref = (q.get('ref') || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  try { if (ref) localStorage.setItem('rpRef', ref); else ref = localStorage.getItem('rpRef') || ''; } catch (_) {}
  if (ref) {
    fetch(API + '/post/ref?code=' + encodeURIComponent(ref)).then(function(r){ return r.json(); }).then(function(j){
      if (j.ok) { var b = document.getElementById('refbox'); b.textContent = j.name + ' さんからのご紹介です'; b.hidden = false; document.getElementById('refRow').hidden = true; }
      else ref = '';
    }).catch(function(){});
  }
  var f = document.getElementById('f'), msg = document.getElementById('msg'), go = document.getElementById('go');
  var NEED = {name:'お名前', kana:'ふりがな', email:'メールアドレス', phone:'電話番号'};
  f.addEventListener('submit', function(e){
    e.preventDefault(); msg.textContent = '';
    var d = {}; ['name','kana','email','phone','instagram','referrer','note','website'].forEach(function(k){ d[k] = document.getElementById(k).value.trim(); });
    d.ref = ref; d.agree = document.getElementById('agree').checked;
    for (var k in NEED) { if (!d[k]) { msg.textContent = '「' + NEED[k] + '」を入力してください。'; return; } }
    if (!d.agree) { msg.textContent = 'ご利用規約とプライバシーポリシーへの同意にチェックを入れてください。'; return; }
    go.disabled = true; go.textContent = 'お支払い画面を開いています…';
    post('/post/apply', d).then(function(j){ location.href = j.checkoutUrl; })
      .catch(function(err){ msg.textContent = err.message; go.disabled = false; go.textContent = '同意して、お支払いへ進む'; });
  });
})();
</script>'''
    return page('お申込み｜リミーPost', 'リミーPost のお申込みページ。', body, script, depth=2)


def build_thanks():
    body = '''<header class="top"><div class="wrap"><p class="eyebrow">THANK YOU</p>
<h1>お申込みありがとうございます</h1></div></header>
<main><div class="wrap"><div class="card">
<p>お支払いを確認しました。<b>「はじめかた」のご案内とご利用規約の写し（PDF）</b>を、メールでお送りしています（数分たっても届かなければ、迷惑メールもご確認ください）。</p>
<h3>次にやること</h3>
<ol>
<li>パソコンで<a href="../../guide/">はじめかたのマニュアル</a>を開く</li>
<li>画面のとおりに、仕組みをご自身の Google にコピーして設定する（30分ほど）</li>
<li>月のはじめに届く質問に答える。あとは決まった日時にインスタへ出ていきます</li>
</ol>
<p class="hint">ご質問は miho.shinohe@remenow.com まで。</p>
</div></div></main>'''
    return page('お申込みありがとうございます｜リミーPost', 'リミーPost のお申込み完了。', body, depth=3)


def main():
    src = open(SRC, encoding='utf-8').read()
    pages = {
        f'post/partner/{PARTNER_SLUG}': build_partner(src),
        f'post/partner/{PARTNER_SLUG}/oboegaki': build_memo_only(src),
        'post/terms': build_terms(src),
        'post/apply': build_apply(src),
        'post/apply/thanks': build_thanks(),
    }
    for sub, content in pages.items():
        d = os.path.join(ROOT, sub)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as fh:
            fh.write(content)
        print('生成:', f'{sub}/index.html')
    for src_dir, rel in ((f'post/partner/{PARTNER_SLUG}/oboegaki', PARTNER_PDF), ('post/terms', TERMS_PDF)):
        pdf = os.path.join(ROOT, rel)
        if os.path.exists(pdf):
            print('あり（同じ版なので作り直さない）:', rel)
            continue
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=5000',
                        f'--print-to-pdf={pdf}', f'file://{os.path.join(ROOT, src_dir, "index.html")}'], check=True, capture_output=True)
        print('生成:', rel, os.path.getsize(pdf), 'bytes')


if __name__ == '__main__':
    main()

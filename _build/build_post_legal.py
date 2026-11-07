# -*- coding: utf-8 -*-
"""リミーPost の販売パートナー覚書・ご利用規約・申込ページを生成する（2026-10-15）。

  python3 _build/build_post_legal.py      （リポジトリ直下で）

原本は ~/remenow-docs/limee-post/06_販売パートナー覚書_ご利用規約.md（第1部＝覚書、第2部＝ご利用規約、第3部＝特商法）。
直すときは原本の md を直し、版（日付）を上げてから実行する。HTML を直接直さない。
受け口は shinomiho-line Worker の src/partner.js（版・URL・PDF の名前は POST と合わせる）。

  post/partner/<PARTNER_SLUG>/            … 覚書の全文＋同意して登録（パートナーにだけ渡す。どこからもリンクしない）
  post/partner/<PARTNER_SLUG>/oboegaki/   … 覚書だけ（PDF の元）
  post/partner/<PARTNER_SLUG>/doui/       … 登録済みの人が新しい版に同意し直す（?t=本人用の合言葉。メールで渡す）
  post/terms/                             … お客さま向け ご利用規約（＋PDF）
  post/apply/                             … お客さまの申込（?ref=紹介コード）。2026-11-03 から LP の「申し込む」からリンクする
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
PARTNER_VERSION = '2026-11-07'
TERMS_VERSION = '2026-11-04'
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
.plans{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 0 18px}@media(max-width:640px){.plans{grid-template-columns:1fr}}
.plan{display:flex;flex-direction:column;gap:4px;background:var(--white);border:3px solid var(--line);border-radius:16px;padding:14px 16px;cursor:pointer}
.plan:has(input:checked){border-color:var(--coral);box-shadow:0 4px 0 var(--line)}
.plan input{accent-color:var(--coral);width:20px;height:20px;margin:0}
.plan .pn{font-weight:900;font-size:18px}.plan .pp{font-size:15px}.plan .pp b{font-size:24px}.plan .pp small{font-size:12px}
[hidden]{display:none !important}
.payway{border:3px solid var(--line);border-radius:16px;background:var(--white);padding:12px 16px;margin:0 0 18px}.payway legend{font-weight:900;padding:0 6px}.payway label{display:flex;gap:10px;align-items:flex-start;padding:8px 0;font-size:15px}.payway input{accent-color:var(--coral);width:20px;height:20px;margin:2px 0 0;flex:none}
.plan ul{margin:6px 0 0;padding-left:18px;font-size:14px}
button.go{display:block;width:100%;font:inherit;font-size:18px;font-weight:900;letter-spacing:.06em;color:#fff;background:var(--coral);border:0;border-radius:999px;padding:16px;cursor:pointer;box-shadow:0 4px 0 #D9573A}
button.go:disabled{opacity:.5;cursor:default}
.msg{margin:12px 0 0;color:var(--err);font-weight:700}
.link{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.link code{flex:1 1 260px;background:var(--cream-2);border-radius:10px;padding:10px 12px;font-size:14px;word-break:break-all}
.link button{font:inherit;font-weight:700;background:var(--ink);color:#fff;border:0;border-radius:999px;padding:10px 16px;cursor:pointer}
.price{font-size:15px}.price b{font-size:24px;font-weight:900}
.q{background:var(--white);border:2px solid var(--line);border-radius:16px;padding:14px 16px;margin:0 0 14px}.ql{font-weight:700;margin:0 0 10px}.qn{display:inline-block;background:var(--yellow);border-radius:999px;font-size:12px;font-weight:900;padding:0 9px;margin-right:8px}.opts{display:grid;gap:8px}.opt-l{display:flex;gap:10px;align-items:center;background:var(--cream);border-radius:10px;padding:8px 12px;cursor:pointer}.opt-l input{width:18px;height:18px;accent-color:var(--coral);flex:none}.scale{display:flex;flex-wrap:wrap;align-items:center;gap:8px}.nums{display:flex;gap:6px}.nums label{cursor:pointer;position:relative}.nums input{position:absolute;opacity:0}.nums span{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;border:2px solid var(--line);background:var(--cream);font-weight:900}.nums input:checked+span{background:var(--coral);border-color:var(--coral);color:#fff}.nums input:focus-visible+span{outline:3px solid var(--yellow)}
.manual h2{border-left:6px solid var(--yellow);padding-left:10px}.quote{background:var(--white);border:2px dashed var(--coral);border-radius:14px;padding:12px 14px}
.steps3{display:grid;gap:12px;margin:0 0 10px}.s3{display:grid;gap:2px;background:var(--white);border:3px solid var(--ink);border-radius:18px;padding:14px 16px;box-shadow:4px 4px 0 var(--ink);text-decoration:none;color:var(--ink)}.s3 .sn{justify-self:start;font-size:12px;font-weight:900;background:var(--ink);color:var(--yellow);border-radius:999px;padding:1px 10px}.s3 b{font-size:18px;font-weight:900}.s3 span{font-size:14px;color:var(--ink-soft)}.s3 em{font-style:normal;font-weight:900;color:var(--coral)}.go3{background:var(--cream-2)}
.refbox{background:var(--cream-2);border-radius:12px;padding:10px 12px;margin:0 0 14px;font-weight:700}
footer{border-top:2px solid var(--line);padding:22px 0 36px;font-size:13px;color:var(--mute)}
footer a{margin-right:12px}
@media print{body{background:#fff;font-size:12px;line-height:1.7}.wrap{max-width:none;padding:0}header.top{padding:0 0 4px}h1{font-size:19px}h2{font-size:13.5px;margin:14px 0 4px;break-after:avoid}a{color:inherit;text-decoration:none}footer{display:none}table{min-width:0;font-size:11px}}
'''


def page(title, desc, body, script='', depth=2, footer=True):
    up = '../' * depth
    foot = f'''<footer><div class="wrap"><p>© <a href="https://remenow.tokyo/">株式会社リミー</a>（代表取締役 四戸美穂）</p>
<p><a href="{up}post/">止まらない投稿</a><a href="{up}post/terms/">ご利用規約</a><a href="{up}privacy.html">プライバシーポリシー</a></p></div></footer>''' if footer else ''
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
<h1>リミーPost<br>販売パートナーのご案内</h1>
<p class="lead">モニターとして無料で使い、あなたが使い方を理解したら、知り合いや交流会などで紹介・販売していただく取り組みです。このページだけで、<b>知る → 確かめる → 登録</b>まで進めます。</p></div></header>
<main><div class="wrap">
<div id="formbox">
<div class="steps3">
<a class="s3" href="../../" target="_blank" rel="noopener"><span class="sn">STEP 1</span><b>リミーPost を知る</b><span>お客さまにお見せする LP です。どんなサービスかを見てください</span><em>LP を開く →</em></a>
<a class="s3" href="manual/" target="_blank" rel="noopener"><span class="sn">STEP 2</span><b>販売パートナーの仕事を知る</b><span>紹介のしかた・お客さま対応の流れ・よくある質問（動画つき）</span><em>マニュアルを開く →</em></a>
<a class="s3 go3" href="#memo"><span class="sn">STEP 3</span><b>覚書を読んで、登録する</b><span>約束ごとを確かめて、このページの下で登録します（3分）</span><em>覚書へ進む ↓</em></a>
</div>
<p class="hint" style="margin:-4px 0 22px">登録すると、スタートの手順（STEP 1〜4）と、あなた専用のリンクがメールで届きます。</p>
<div class="card" id="memo">
<p class="eyebrow" style="margin:0 0 8px">覚書のポイント</p>
<ul class="key">
<li>あなたが使い方を理解したら、<b>登録から2週間以内</b>を目安に紹介を始めてください</li>
<li>モニター中は、初期登録費用・月額とも<b>無料</b>（通常は、月額プラン＝初期 19,800円＋月 4,980円か、買い切りプラン＝50,000円・いずれも税込）。感想はアンケートで教えてください</li>
<li>無料期間が終わって続けるときは、<b>月 4,980円</b>から（初期費用はかかりません）</li>
<li>お客さまの申込は<b>あなた専用の紹介リンク</b>から。ご契約と代金の受け取りはリミー</li>
<li>お客さまの最初のお支払いに対して、1人につき1回お支払い（月額プラン＝50％で<b>12,390円</b>・買い切りプラン＝25％で<b>12,500円</b>）</li>
<li>支払いは、お客さまのお支払いを確認した月の<b>翌月末まで</b>に振込（手数料はリミー）</li>
<li>紹介したお客さまのサポートをお願いします。難しくないので、1か月ほどでお客さまは使いこなせる想定です</li>
<li>目標は<b>月3件くらい</b>のご紹介（義務ではありません）。1件もなかった月は15分ほど一緒に振り返り、3か月続けて0件なら無料期間を終えるか相談します</li>
<li>やめたいときは、いつでもひと言で。やめる日までのお申込みの報酬はお支払い</li>
<li>2か月目以降の月額と、新しい版への乗り換え・買い直しは報酬の対象外（報酬は新しいお客さまを紹介してくれたことへのお礼）</li>
</ul>
</div>

<h2>STEP 3　覚書の全文</h2>
<div class="legal">{memo}</div>
<p class="hint">PDF：<a href="oboegaki_{PARTNER_VERSION}.pdf" target="_blank" rel="noopener">覚書（{PARTNER_VERSION} 版）</a>。同意のあと、控えをメールでもお送りします。</p>

<h2>STEP 3　ご登録</h2>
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
<p>覚書の控え（PDF）・申込書の控え・営業用の LP・お客さまの申込書・感想アンケート・販売パートナーマニュアルを、<b>1通のメールにまとめて</b>お送りしました。</p>
<p class="refbox">メールは <b>post@mail.remenow.tokyo</b>（しのみほ（リミーPost））から届きます。数分たっても見当たらないときは、<b>迷惑メールのフォルダ</b>を見てください。入っていたら「迷惑メールではない」を押すと、次から受信トレイに届きます。</p>
<h3>営業に使う LP（あなた専用）</h3>
<div class="link"><code id="lp"></code><button type="button" class="cpy" data-t="lp">コピー</button></div>
<p class="hint">お客さまにはこのリンクを。開くと「あなたからのご紹介」と料金が出て、申込ボタンがあなた専用の申込書につながります。</p>
<h3>お客さまの申込書（あなた専用）</h3>
<div class="link"><code id="ref"></code><button type="button" class="cpy" data-t="ref">コピー</button></div>
<p class="hint">このどちらかから申し込んだお客さまが、最初のお支払いを済ませると報酬の対象になります。</p>
<h3>次にやること</h3>
<ol>
<li>ご自身のリミーPost を設定する（<a href="../../guide/">はじめかたのマニュアル</a>）。モニター中は無料です</li>
<li>紹介する前に、<a id="manLink" href="manual/">販売パートナーマニュアル</a>を読む（紹介文の例・お客さま対応の流れ）</li>
<li>設定のあと・投稿が出たあとに、<a id="fbLink" href="kansou/">感想アンケート</a>に答える（選ぶだけ・5分）</li>
<li>あなたが使い方を理解したら、営業用 LP で、知り合いや交流会などで紹介を始める（登録から2週間以内が目安）</li>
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
      document.getElementById('ref').textContent = j.link; document.getElementById('lp').textContent = j.lp || ''; if (j.feedback) document.getElementById('fbLink').href = j.feedback; document.getElementById('manLink').href = 'manual/?c=' + j.code;
      document.getElementById('formbox').hidden = true; document.getElementById('done').hidden = false; window.scrollTo(0, 0);
    }).catch(function(err){ msg.textContent = err.message; go.disabled = false; go.textContent = '同意して登録する'; });
  });
  document.querySelectorAll('.cpy').forEach(function(b){ b.addEventListener('click', function(){
    var t = document.getElementById(b.dataset.t).textContent;
    (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function(){ b.textContent = 'コピーしました'; }, function(){});
  }); });
})();
</script>'''
    return page('販売パートナーのご案内｜リミーPost', 'リミーPost 販売パートナーのご案内・覚書・登録。', body, script, depth=3)


# 感想アンケート（2026-10-15 社長「設問を決めた方が答えやすい。最後に自由に書き込み欄」）。
# 設問を変えるときはここだけ直す（Worker は [設問, 答え] をそのまま保存する）。何度でも答えられる。
FEEDBACK = [
    ('stage', 'いま、どこまで進みましたか', 'radio', ['設定の途中', '設定が終わった', '1回目の質問に答えた', '投稿がインスタに出た']),
    ('time', '最初の設定に、どれくらいかかりましたか', 'radio', ['30分以内', '30分〜1時間', '1〜2時間', '2時間より長い', 'まだ終わっていない']),
    ('stuck', '設定で、止まったり迷ったりしたところ（いくつでも）', 'check', ['Google にコピーする・許可する', 'AI（Gemini）の鍵を貼る', 'インスタをビジネスアカウントにする', 'Buffer に登録する・インスタと Threads をつなぐ', 'Buffer の鍵を貼る', 'デザインを選ぶ', 'とくになし']),
    ('manual', 'はじめかたのマニュアル（画面写真・動画）は分かりやすかったですか', 'scale', ['分かりにくい', 'とても分かりやすい']),
    ('interview', '毎月の質問に答えるのは、どうでしたか', 'radio', ['話しやすかった', 'ふつう', '答えにくかった', 'まだ答えていない']),
    ('words', 'できた投稿は「自分の言葉」らしいですか', 'scale', ['自分らしくない', 'とても自分らしい']),
    ('design', 'デザイン（見た目）の満足度', 'scale', ['いまひとつ', 'とても満足']),
    ('price', '料金（月額プラン＝初期 19,800円＋月 4,980円／買い切りプラン＝50,000円・税込）は、どう感じますか', 'radio', ['安い', 'ちょうどいい', '少し高い', '高い']),
    ('recommend', '知り合いにすすめたいですか', 'scale', ['すすめない', 'ぜひすすめたい']),
    ('who', 'すすめるとしたら、どんな人に（いくつでも）', 'check', ['個人事業主・ひとり社長', 'サロン・美容', '講師・コーチ・コンサル', 'お店（飲食・小売）', '士業・専門職', 'その他']),
    ('quote', 'この感想を、紹介（サイト・SNS）に使ってもよいですか', 'radio', ['お名前つきでよい', 'お名前なし（匿名）ならよい', '使わないでほしい']),
    ('free', '自由にどうぞ（よかったこと・分かりにくかったこと・ほしい機能など）', 'text', []),
]

# お客さまアンケート（2026-10-15 社長「顧客にも不定期で。リミーから一斉配信」）。/admin/post のボタンで、支払い中の全員に ?a=受付番号 つきで届く
CUSTOMER_SURVEY = [
    ('since', '止まらない投稿 を使い始めて、どれくらいですか', 'radio', ['1か月未満', '1〜3か月', '3〜6か月', '6か月以上']),
    ('interview', '毎月の質問に答えるのは、どうですか', 'radio', ['話しやすい', 'ふつう', '答えにくい', '答えていない月がある']),
    ('words', '投稿は「自分の言葉」らしいですか', 'scale', ['自分らしくない', 'とても自分らしい']),
    ('design', 'デザイン（見た目）の満足度', 'scale', ['いまひとつ', 'とても満足']),
    ('effect', 'インスタで変わったこと（いくつでも）', 'check', ['いいね・保存が増えた', 'フォロワーが増えた', '問い合わせ・申込・来店につながった', '投稿が続くようになった', 'まだ分からない', 'とくに変わらない']),
    ('effort', '投稿にかける手間は、どうなりましたか', 'radio', ['とても減った', '少し減った', '変わらない', '増えた']),
    ('price', 'いまの料金は、どう感じますか', 'radio', ['安い', 'ちょうどいい', '少し高い', '高い']),
    ('cancel', 'やめようと思ったことはありますか', 'radio', ['ない', '少しある', 'ある']),
    ('recommend', '知り合いにすすめたいですか', 'scale', ['すすめない', 'ぜひすすめたい']),
    ('quote', 'この感想を、紹介（サイト・SNS）に使ってもよいですか', 'radio', ['お名前つきでよい', 'お名前なし（匿名）ならよい', '使わないでほしい']),
    ('free', '自由にどうぞ（よかったこと・困っていること・ほしい機能など）', 'text', []),
]

FEEDBACK_JS = '''
  var code = (q.get('c') || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  var app = (q.get('a') || '').replace(/[^a-z0-9-]/gi, '');
  if (app) {
    fetch(API + '/post/who?a=' + encodeURIComponent(app)).then(function(r){ return r.json(); }).then(function(j){
      if (j.ok) { var w = document.getElementById('who'); w.textContent = j.name + ' さまの回答として送ります'; w.hidden = false; document.getElementById('nameRow').hidden = true; }
      else app = '';
    }).catch(function(){});
  }
  if (code) {
    fetch(API + '/post/ref?code=' + encodeURIComponent(code)).then(function(r){ return r.json(); }).then(function(j){
      if (j.ok) { var w = document.getElementById('who'); w.textContent = j.name + ' さんの回答として送ります'; w.hidden = false; document.getElementById('nameRow').hidden = true; }
      else code = '';
    }).catch(function(){});
  }
  var f = document.getElementById('f'), msg = document.getElementById('msg'), go = document.getElementById('go');
  f.addEventListener('submit', function(e){
    e.preventDefault(); msg.textContent = '';
    var answers = [].map.call(document.querySelectorAll('.q'), function(el){
      var kind = el.dataset.kind, v;
      if (kind === 'text') v = el.querySelector('textarea').value.trim();
      else v = [].map.call(el.querySelectorAll('input:checked'), function(i){ return i.value; }).join('、');
      if (kind === 'scale' && v) v = v + ' / 5';
      return [el.dataset.label, v];
    });
    var d = { code: code, app: app, name: document.getElementById('name').value.trim(), answers: answers, website: document.getElementById('website').value };
    if (!code && !app && !d.name) { msg.textContent = '「お名前」を入力してください。'; return; }
    if (!answers.some(function(a){ return a[1]; })) { msg.textContent = '1つ以上答えてください。'; return; }
    go.disabled = true; go.textContent = '送っています…';
    post(PATH, d).then(function(){ f.hidden = true; document.getElementById('done').hidden = false; window.scrollTo(0, 0); })
      .catch(function(err){ msg.textContent = err.message; go.disabled = false; go.textContent = '送る'; });
  });
'''


def build_feedback(questions=None, title='止まらない投稿<br>使ってみた感想アンケート', lead='選ぶだけ・5分ほどです。答えられるところだけで大丈夫。何度でも答えられるので、設定のあと・投稿が出たあと、それぞれ教えてください。', path='/post/partner/feedback', depth=4):
    qs = ''
    for i, (key, label, kind, opts) in enumerate(questions or FEEDBACK, 1):
        if kind in ('radio', 'check'):
            t = 'radio' if kind == 'radio' else 'checkbox'
            body = '<div class="opts">' + ''.join(f'<label class="opt-l"><input type="{t}" name="{key}" value="{o}"><span>{o}</span></label>' for o in opts) + '</div>'
        elif kind == 'scale':
            body = (f'<div class="scale"><span class="hint">{opts[0]}</span><div class="nums">'
                    + ''.join(f'<label><input type="radio" name="{key}" value="{n}"><span>{n}</span></label>' for n in range(1, 6))
                    + f'</div><span class="hint">{opts[1]}</span></div>')
        else:
            body = f'<textarea name="{key}" placeholder="なんでも。箇条書きでも大丈夫です"></textarea>'
        qs += f'<div class="q" data-kind="{kind}" data-label="{label}"><p class="ql"><span class="qn">Q{i}</span>{label}</p>{body}</div>\n'
    body = f"""<header class="top"><div class="wrap"><p class="eyebrow">FEEDBACK</p>
<h1>{title}</h1>
<p class="lead">{lead}</p></div></header>
<main><div class="wrap">
<form id="f" novalidate>
<div class="row" id="nameRow"><label class="lb" for="name">お名前<span class="req">必須</span></label><input type="text" id="name" autocomplete="name"></div>
<p class="refbox" id="who" hidden></p>
{qs}
<div class="hp" aria-hidden="true"><label>website<input type="text" id="website" tabindex="-1" autocomplete="off"></label></div>
<button class="go" type="submit" id="go">送る</button>
<p class="msg" id="msg" role="alert"></p>
</form>
<div id="done" class="card" hidden><h2 style="margin-top:0">ありがとうございます</h2><p>感想を受け取りました。いただいた声で、マニュアルと仕組みを直していきます。</p><p class="hint">次の段階（投稿が出たあとなど）でも、同じページからまた答えられます。</p></div>
</div></main>"""
    script = '<script>\n(function(){' + COMMON_JS + f'  var PATH = "{path}";' + FEEDBACK_JS + '})();\n</script>'
    return page('アンケート｜止まらない投稿', '止まらない投稿 のアンケート。', body, script, depth=depth)


GUIDE_CSS = """
:root{--cream:#FFF8E7;--cream-2:#FFF1CC;--yellow:#FFC93C;--coral:#FF7A59;--ink:#1F2A44;--ink-soft:#4A5470;--white:#FFFFFF;--line:#F0DFAF;--mint:#2E9D74;--mint-soft:#E3F5EC;
--round:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Hiragino Sans",sans-serif}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;overflow-x:clip}
body{margin:0;background:var(--cream);color:var(--ink);font-family:var(--round);font-weight:500;font-size:17px;line-height:1.9;letter-spacing:.02em;-webkit-font-smoothing:antialiased;font-feature-settings:"palt" 1}
.wrap{max-width:720px;margin:0 auto;padding-inline:18px;padding-block:28px 90px;display:flex;flex-direction:column;gap:40px}
h1,h2,h3{margin:0;font-weight:900;line-height:1.4;text-wrap:balance}
h1{font-size:38px}h3{font-size:19px}p{margin:0}
a{color:var(--ink);text-decoration-color:var(--coral);text-decoration-thickness:2px}
.lead{color:var(--ink-soft)}
.mk{background:linear-gradient(transparent 58%,var(--yellow) 58%,var(--yellow) 92%,transparent 92%);padding:0 .1em;color:var(--ink);font-weight:900}
header{position:relative;display:flex;flex-direction:column;gap:14px}
header::after{content:"";position:absolute;right:-120px;top:-120px;width:250px;height:250px;border-radius:50%;background:var(--yellow);opacity:.55;z-index:-1}
.badges{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.badge{display:inline-flex;align-items:center;gap:8px;background:var(--white);border:2px solid var(--ink);border-radius:999px;padding:6px 16px 6px 8px;font-weight:900;font-size:15px;box-shadow:3px 3px 0 var(--ink)}
.badge i{width:26px;height:26px;border-radius:50%;background:var(--yellow);display:inline-grid;place-items:center;font-style:normal;font-size:14px}
.ptag{display:inline-block;font-size:14px;font-weight:900;letter-spacing:.06em;padding:5px 14px;border-radius:999px;background:var(--ink);color:var(--yellow);transform:rotate(-2deg)}
.pband{background:var(--ink);color:var(--yellow);font-weight:900;font-size:13px;text-align:center;padding:8px 16px;letter-spacing:.04em}
.toc{background:var(--white);border:3px solid var(--ink);border-radius:22px;padding:16px 20px;box-shadow:5px 5px 0 var(--ink);display:grid;gap:2px}
.toc b{font-size:13px;font-weight:900;color:#fff;background:var(--coral);border-radius:999px;padding:2px 12px;justify-self:start;margin-bottom:6px}
.toc a{text-decoration:none;font-weight:700;display:grid;grid-template-columns:2.2em 1fr;gap:8px;padding:8px 0;border-bottom:2px dashed var(--line);align-items:baseline}
.toc a:last-of-type{border-bottom:0}
.toc em{font-style:normal;font-weight:900;color:var(--coral)}
.step{background:var(--white);border:3px solid var(--ink);border-radius:22px;box-shadow:5px 5px 0 var(--ink);overflow:hidden;scroll-margin-top:16px}
.step>.hd{display:grid;grid-template-columns:52px minmax(0,1fr);gap:12px;align-items:center;padding:16px 18px;background:var(--cream-2);border-bottom:3px solid var(--ink)}
.step>.hd .n{width:52px;height:52px;border-radius:50%;background:var(--yellow);border:3px solid var(--ink);display:grid;place-items:center;font-weight:900;font-size:22px}
.step>.bd{padding:18px;display:flex;flex-direction:column;gap:12px;font-size:16px}
.bd ul,.bd ol{margin:0;padding-left:1.3em}.bd li{margin:0 0 6px}
.bd strong{font-weight:900;background:linear-gradient(transparent 62%,var(--yellow) 62%)}
.tbl{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:15px}
th,td{border:2px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{background:var(--cream-2);font-weight:900;white-space:nowrap}
.vid{display:flex;flex-direction:column;gap:6px}.vid video{width:100%;aspect-ratio:16/9;border:2px solid var(--ink);border-radius:14px;background:#1F2A44;display:block}.vid span{font-size:13px;font-weight:900;color:var(--ink-soft)}
.say{background:var(--white);border:2px solid var(--coral);border-radius:16px;padding:12px 16px;font-size:15px}
.say b{color:var(--coral);font-weight:900}
@media (max-width:480px){h1{font-size:32px}}
"""

MANUAL_SRC = os.path.expanduser('~/remenow-docs/limee-post/07_販売パートナーマニュアル.md')


def build_manual():
    """販売パートナーマニュアル（2026-10-15）。原本は limee-post/07。登録メールにリンクが入る。
    見た目ははじめかた（post/guide/）と同じ型。ひと目で販売パートナー用と分かるよう、紺の「販売パートナー専用」の札と帯を付ける。"""
    import re as _re
    md = section(open(MANUAL_SRC, encoding='utf-8').read(), '本文')
    html_ = md_to_html(md).replace('<p>&gt; ', '<p class="say"><b>紹介文の例</b><br>')
    LINKS = {'lp': 'https://remenow.tokyo/post/', 'apply': 'https://remenow.tokyo/post/apply/', 'kansou': '../kansou/', 'guide': '../../../guide/', 'memo': '../'}
    html_ = _re.sub(r'\[\[(\w+):(.*?)\]\]', lambda m: f'<a class="ulink" data-k="{m.group(1)}" href="{LINKS[m.group(1)]}" target="_blank" rel="noopener">{m.group(2)}</a>', html_)
    parts = _re.split(r'<h2>(.*?)</h2>', html_)[1:]
    chapters = list(zip(parts[0::2], parts[1::2]))
    toc = ''.join(f'<a href="#c{i}"><em>{i}</em>{t}</a>' for i, (t, _) in enumerate(chapters, 1))
    # 章ごとの動画（字幕つき・音なし。キットは ~/contents/remepost/20261015_partner-manual/video）。章の見出しで当てる
    VIDEOS = {'あなた専用の URL': 'p3', '紹介のしかた': 'p4', 'お客さま対応の流れ': 'p5', 'つまずきやすいところ': 'p6'}
    def vid(t):
        k = next((v for key, v in VIDEOS.items() if t.startswith(key)), None)
        return f'<div class="vid"><video controls playsinline preload="none" poster="video/{k}.jpg"><source src="video/{k}.mp4" type="video/mp4"></video><span>動画で見る（25秒・音なし）</span></div>' if k else ''
    cards = ''.join(f'<section class="step" id="c{i}"><div class="hd"><span class="n">{i}</span><h3>{t}</h3></div><div class="bd">{vid(t)}{c}</div></section>' for i, (t, c) in enumerate(chapters, 1))
    css = GUIDE_CSS
    return f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex">
<title>販売パートナーマニュアル｜リミーPost</title><link rel="icon" type="image/png" href="../../../../favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<div class="pband">販売パートナーの方だけにお渡ししているページです（お客さまには送らないでください）</div>
<div class="wrap">
<header>
<span class="badges"><span class="badge"><i>✎</i>リミーPost</span><span class="ptag">販売パートナー専用</span></span>
<h1>販売パートナー<br>マニュアル</h1>
<p><span class="mk">紹介して、設定をお手伝いするだけ。</span></p>
<p class="lead">紹介のしかた（そのまま使える紹介文つき）、お客さま対応の流れ、つまずきやすいところ、よくある質問（Q&A）をまとめました。迷ったら、このページに戻ってきてください。</p>
</header>
<nav class="toc" aria-label="もくじ"><b>もくじ</b>{toc}</nav>
{cards}
<p class="lead" style="font-size:14px">覚書の全文：<a href="../">販売パートナー（モニター）の覚書</a>　自分とお客さまの設定：<a href="../../../guide/">はじめかたのマニュアル</a></p>
</div>
<script>
/* 登録メールのリンク（?c=パートナー番号）で開いたときだけ、③④⑤ を本人専用の URL にする */
(function(){{
  var c = (new URLSearchParams(location.search).get('c') || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  if (!c) return;
  fetch('https://shinomiho-line.remeops.workers.dev/post/ref?code=' + encodeURIComponent(c)).then(function(r){{ return r.json(); }}).then(function(j){{
    if (!j.ok) return;
    var U = {{lp: 'https://remenow.tokyo/post/?ref=' + c, apply: 'https://remenow.tokyo/post/apply/?ref=' + c, kansou: '../kansou/?c=' + c}};
    document.querySelectorAll('a.ulink').forEach(function(a){{ if (U[a.dataset.k]) {{ a.href = U[a.dataset.k]; a.insertAdjacentHTML('afterend', '<br><a href="' + a.href + '" target="_blank" rel="noopener" style="font-size:13px;word-break:break-all">' + a.href + '</a>'); }} }});
    var t = document.querySelector('.ptag'); if (t) t.textContent = j.name + ' さん専用';
  }}).catch(function(){{}});
}})();
</script>
</body></html>"""


def build_reagree(src):
    """登録済みのパートナーが、新しい版の覚書に同意し直すページ（2026-11-07）。?t=本人用の合言葉 で開く。受け口は Worker の /post/partner/reagree"""
    memo = md_to_html(section(src, '第1部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">PARTNER ／ {PARTNER_VERSION} 版</p>
<h1>覚書の更新の<br>ご確認</h1>
<p class="lead">販売パートナーの覚書を新しくしました。内容をご確認のうえ、同意をお願いします。</p></div></header>
<main><div class="wrap">
<div id="formbox">
<h2>変わったところ</h2>
<ul>
<li>料金：お客さまは、月額プラン（初期 19,800円＋月 4,980円）と買い切りプラン（50,000円）から選びます（いずれも税込）</li>
<li>報酬：お客さまの最初のお支払いに対して、1人につき1回（月額プラン＝50％で<b>12,390円</b>・買い切りプラン＝25％で<b>12,500円</b>）</li>
<li>新しい版への乗り換え・買い直しは、報酬の対象外です</li>
<li>自動投稿に使う外部サービスは Buffer になりました（インスタと Threads）</li>
</ul>
<h2 id="memo">覚書の全文</h2>
<div class="card">{memo}</div>
<p class="hint">PDF：<a href="../oboegaki_{PARTNER_VERSION}.pdf" target="_blank" rel="noopener">覚書（{PARTNER_VERSION} 版）</a></p>
<form id="f" novalidate>
<div class="row"><label class="agree"><input type="checkbox" id="agree"><span>上の「リミーPost 販売パートナー（モニター）に関する覚書」（{PARTNER_VERSION} 版）を読み、同意します。</span></label></div>
<button class="go" type="submit" id="go">同意する</button>
<p class="msg" id="msg" role="alert"></p>
</form>
</div>
<div id="done" class="card" hidden>
<h2 style="margin-top:0">ありがとうございます</h2>
<p>覚書（{PARTNER_VERSION} 版）への同意を受け付けました。控えのご案内をメールでお送りします。</p>
</div>
</div></main>'''
    script = '''<script>
(function(){''' + COMMON_JS + '''
  var f = document.getElementById('f'), msg = document.getElementById('msg'), go = document.getElementById('go');
  var t = new URLSearchParams(location.search).get('t') || '';
  if (!t) { msg.textContent = 'このページは、メールのボタンから開いてください。'; go.disabled = true; }
  f.addEventListener('submit', function(e){
    e.preventDefault(); msg.textContent = '';
    if (!document.getElementById('agree').checked) { msg.textContent = '同意のチェックを入れてください。'; return; }
    go.disabled = true; go.textContent = '送信しています…';
    post('/post/partner/reagree', {t: t, agree: true}).then(function(){
      document.getElementById('formbox').hidden = true; document.getElementById('done').hidden = false; window.scrollTo(0, 0);
    }).catch(function(err){ msg.textContent = err.message; go.disabled = false; go.textContent = '同意する'; });
  });
})();
</script>'''
    return page('覚書の更新のご確認｜リミーPost', 'リミーPost 販売パートナー覚書の更新', body, script, depth=4, footer=False)


def build_memo_only(src):
    memo = md_to_html(section(src, '第1部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">MEMORANDUM ／ {PARTNER_VERSION} 版</p>
<h1>リミーPost 販売パートナー（モニター）に関する覚書</h1></div></header>
<main><div class="wrap">{memo}</div></main>'''
    return page('販売パートナーの覚書｜リミーPost', 'リミーPost 販売パートナー覚書', body, depth=4, footer=False)


def build_terms(src):
    terms = md_to_html(section(src, '第2部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">TERMS ／ {TERMS_VERSION} 版</p>
<h1>リミーPost ご利用規約</h1><p class="lead">株式会社リミー ／ 「止まらない投稿」の名前で提供しています（本文の「リミーPost」は同じサービスです）</p></div></header>
<main><div class="wrap">{terms}
<p class="hint" style="margin-top:20px">PDF：<a href="kiyaku_{TERMS_VERSION}.pdf">ご利用規約（{TERMS_VERSION} 版）</a></p></div></main>'''
    return page('ご利用規約｜リミーPost', 'リミーPost のご利用規約。', body, depth=2)


def build_apply(src):
    tok = md_to_html(section(src, '第3部'))
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">APPLICATION</p>
<h1>止まらない投稿 のお申込み</h1><p class="lead">話すだけで、あなたの言葉が毎週インスタに。（<a href="../">止まらない投稿 とは</a>）</p></div></header>
<main><div class="wrap">
<div id="refbox" class="refbox" hidden></div>
<div class="plans" role="radiogroup" aria-label="プランを選ぶ">
<label class="plan"><input type="radio" name="plan" value="sub" checked>
<span class="pn">月額プラン</span>
<span class="pp">初期 <b>19,800円</b>＋月 <b>4,980円</b><small>（税込）</small></span>
<ul>
<li>いつでも解約できる（その月の末日までのお知らせで翌月分から止めます）</li>
<li>インスタや Buffer の仕様が変わって止まったときの直しも、流行りに合わせた新しい版も、<b>ずっと追加の料金なし</b></li>
<li>お申込みのときに、初期登録費用と1か月目の月額をカードで。2か月目からは毎月同じ日に自動で引き落とし</li>
</ul></label>
<label class="plan"><input type="radio" name="plan" value="buyout">
<span class="pn">買い切りプラン</span>
<span class="pp"><b>50,000円</b><small>（税込）・一度だけ</small></span>
<ul>
<li>月額はかかりません。半年より長く使うなら、こちらがおトク</li>
<li>使い方の質問は、公式 LINE でお支払いから<b>30日以内</b></li>
<li>お支払いから<b>3か月</b>は、仕様が変わって止まったときの直しが追加の料金なし</li>
<li>そのあとの直しや新しい版は、乗り換え価格 <b>30,000円</b>（その版が出てから30日以内。過ぎたら50,000円。設定と記録はそのまま引っ越せます）</li>
</ul></label>
</div>
<fieldset class="payway" id="payway" hidden><legend>お支払い方法</legend>
<label><input type="radio" name="pay" value="card" checked><span><b>クレジットカード</b>　すぐに「はじめかた」が届きます</span></label>
<label><input type="radio" name="pay" value="bank"><span><b>銀行振込</b>　振込先をメールでお送りします。7日以内にお振込みください（手数料はご負担ください）。入金の確認後に「はじめかた」が届きます（通常1〜2営業日ほど）</span></label>
</fieldset>
<div class="card">
<ul>
<li>お支払いのあと、すぐに「はじめかた」のご案内がメールで届きます（銀行振込は入金の確認後。最初の設定だけパソコンで）</li>
<li>仕組みはあなたの Google の中で動きます。Google・Buffer・Instagram・Threads などはご自身のアカウントで（この使い方なら無料の範囲の見込み）</li>
<li>初期登録費用・お支払い済みの月額・買い切りの代金は返金できません</li>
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
<div class="row"><label class="agree"><input type="checkbox" id="agree"><span><a href="../terms/" target="_blank" rel="noopener">ご利用規約（規約上の名称：リミーPost）</a>（月額プラン＝初期19,800円・月額4,980円、いつでも解約可／買い切りプラン＝50,000円／いずれも税込・お支払い済みの代金は返金なし）と<a href="../../privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>を読み、同意して申し込みます。</span></label></div>
<button class="go" type="submit" id="go">同意して、お支払いへ進む</button>
<p class="msg" id="msg" role="alert"></p>
<p class="hint" style="margin-top:10px" id="payhint">ボタンを押すと、カードのお支払い画面（Stripe）が開きます。</p>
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
  var pv = function(n){ return (document.querySelector('input[name=' + n + ']:checked') || {}).value; };
  var isBank = function(){ return pv('plan') === 'buyout' && pv('pay') === 'bank'; };
  var goLabel = function(){ return isBank() ? '同意して、銀行振込で申し込む' : '同意して、お支払いへ進む'; };
  var syncPay = function(){
    document.getElementById('payway').hidden = pv('plan') !== 'buyout';
    document.getElementById('payhint').textContent = isBank() ? 'ボタンを押すと、振込先がメールで届きます。振込名義は、ふりがなと同じにしてください。' : 'ボタンを押すと、カードのお支払い画面（Stripe）が開きます。';
    go.textContent = goLabel();
  };
  document.querySelectorAll('input[name=plan],input[name=pay]').forEach(function(x){ x.addEventListener('change', syncPay); });
  syncPay();
  var NEED = {name:'お名前', kana:'ふりがな', email:'メールアドレス', phone:'電話番号'};
  f.addEventListener('submit', function(e){
    e.preventDefault(); msg.textContent = '';
    var d = {}; ['name','kana','email','phone','instagram','referrer','note','website'].forEach(function(k){ d[k] = document.getElementById(k).value.trim(); });
    d.ref = ref; d.agree = document.getElementById('agree').checked;
    d.plan = pv('plan') || 'sub';
    d.pay = isBank() ? 'bank' : 'card';
    for (var k in NEED) { if (!d[k]) { msg.textContent = '「' + NEED[k] + '」を入力してください。'; return; } }
    if (!d.agree) { msg.textContent = 'ご利用規約とプライバシーポリシーへの同意にチェックを入れてください。'; return; }
    go.disabled = true; go.textContent = isBank() ? '受け付けています…' : 'お支払い画面を開いています…';
    post('/post/apply', d).then(function(j){ location.href = j.bank ? 'thanks/?bank=1' : j.checkoutUrl; })
      .catch(function(err){ msg.textContent = err.message; go.disabled = false; go.textContent = goLabel(); });
  });
})();
</script>'''
    return page('お申込み｜止まらない投稿', '止まらない投稿 のお申込みページ。', body, script, depth=2)


def build_thanks():
    body = '''<header class="top"><div class="wrap"><p class="eyebrow">THANK YOU</p>
<h1>お申込みありがとうございます</h1></div></header>
<main><div class="wrap"><div class="card" id="bankdone" hidden>
<h3>銀行振込のお申込みを受け付けました</h3>
<p><b>振込先と金額</b>を、メールでお送りしました。7日以内にお振込みください（数分たっても届かなければ、迷惑メールもご確認ください）。</p>
<p>入金を確認したら、<b>「はじめかた」のご案内とご利用規約の写し（PDF）</b>をメールでお送りします（通常1〜2営業日ほど）。</p>
<p class="hint">ご質問は miho.shinohe@remenow.com まで。</p>
</div><div class="card" id="carddone">
<p>お支払いを確認しました。<b>「はじめかた」のご案内とご利用規約の写し（PDF）</b>を、メールでお送りしています（数分たっても届かなければ、迷惑メールもご確認ください）。</p>
<h3>次にやること</h3>
<ol>
<li>パソコンで<a href="../../guide/">はじめかたのマニュアル</a>を開く</li>
<li>画面のとおりに、仕組みをご自身の Google にコピーして設定する（30分ほど）</li>
<li>月のはじめに届く質問に答える。あとは決まった日時にインスタへ出ていきます</li>
</ol>
<p class="hint">ご質問は miho.shinohe@remenow.com まで。</p>
</div></div></main>
<script>try{if(new URLSearchParams(location.search).get('bank')){document.getElementById('bankdone').hidden=false;document.getElementById('carddone').hidden=true;}}catch(_){}</script>'''
    return page('お申込みありがとうございます｜止まらない投稿', '止まらない投稿 のお申込み完了。', body, depth=3)


def main():
    src = open(SRC, encoding='utf-8').read()
    pages = {
        f'post/partner/{PARTNER_SLUG}': build_partner(src),
        f'post/partner/{PARTNER_SLUG}/oboegaki': build_memo_only(src),
        f'post/partner/{PARTNER_SLUG}/doui': build_reagree(src),
        f'post/partner/{PARTNER_SLUG}/kansou': build_feedback(),
        f'post/partner/{PARTNER_SLUG}/manual': build_manual(),
        'post/kansou': build_feedback(CUSTOMER_SURVEY, '止まらない投稿<br>使い心地のアンケート', '選ぶだけ・3分ほどです。答えられるところだけで大丈夫です。いただいた声で、マニュアルと仕組みを直していきます。', '/post/feedback', 2),
        'post/terms': build_terms(src),
        'post/apply': build_apply(src),
        'post/apply/thanks': build_thanks(),
    }
    for sub, content in pages.items():
        d = os.path.join(ROOT, sub)
        os.makedirs(d, exist_ok=True)
        if sub.startswith('post/apply'):
            for _old, _new in (('#FFF8E7', '#FFF3EE'), ('#FFF1CC', '#FFE4DB'), ('#FFC93C', '#FFB199'), ('#F0DFAF', '#F6D3C8')):
                content = content.replace(_old, _new)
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

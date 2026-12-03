"""キットの共通の申込書（全商品・カード）。非公開。

2026-12-03 社長「やはりキットの分割は辞めたい。カード会社の分割に頼って欲しい」→ 新しい申込は一括だけ（回数は Worker の SPLIT.max=1 から。1回だけのときは回数の欄を隠す）。
分割・リボはお客さまとカード会社のあいだ。12/3 までの分割のお客さまは Worker がそのまま最後の回まで回す。

2026-11-16 社長「つどつど何回払いって払えるように、一つの URL でできる申込書」。
- 出力：kit/bunkatsu-r4m8t/index.html（本体）と kit/prompt/split-h7q3k/index.html（旧 2回払いの申込書。同じページで、既定は AIプロンプト全部・2回）
- どちらも noindex・どこからもリンクしない・sitemap に載せない
- ?item=商品&n=回数 で選んだ状態で開く。商品と値段は Worker の /kit/split/info から（値段を変えたら Worker 側だけ直せばよい）
- 受け口：shinomiho-line Worker の /kit/split/buy（src/split.js）。紹介は /kit/ref.js

python3 _build/build_split.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://shinomiho-line.remeops.workers.dev/kit/split'
PAGES = [('kit/bunkatsu-r4m8t', '', ''), ('kit/prompt/split-h7q3k', '', '')]

HTML = r'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>お申込み｜株式会社リミー</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>
:root{--ink:#1F2A44;--ink-soft:#56607A;--bg:#FFF6E5;--card:#fff;--line:#EADFC8;--accent:#FF7A59;--ng:#C0392B}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Hiragino Sans",sans-serif;font-size:16px;line-height:1.8;padding:32px max(16px,env(safe-area-inset-right,0px)) 64px max(16px,env(safe-area-inset-left,0px))}
.wrap{max-width:640px;margin:0 auto}
.tag{display:inline-block;background:var(--ink);color:#fff;font-weight:700;font-size:13px;border-radius:999px;padding:3px 14px}
h1{font-size:26px;line-height:1.45;margin:12px 0 8px;font-weight:900;text-wrap:balance}
.lead{color:var(--ink-soft);margin:0 0 20px}
.card{background:var(--card);border:2px solid var(--ink);border-radius:18px;padding:22px 20px;margin:0 0 18px;box-shadow:5px 5px 0 var(--ink)}
.card h2{font-size:18px;margin:0 0 10px}
table{width:100%;border-collapse:collapse;font-size:15px}
td{padding:7px 4px;border-bottom:1px dashed var(--line);vertical-align:top}
td:last-child{text-align:right;font-weight:700;white-space:nowrap}
tr.sum td{border-bottom:0;font-size:17px;font-weight:900}
[hidden]{display:none!important}
label{display:block;font-weight:700;margin:14px 0 4px}
input[type=text],input[type=email],select{width:100%;font:inherit;padding:12px 14px;border:2px solid var(--ink);border-radius:12px;background:#fff;color:var(--ink)}
.sub{display:block;font-weight:500;font-size:12.5px;color:var(--ink-soft)}
.chk{display:flex;gap:10px;align-items:flex-start;font-weight:500;margin:14px 0 0;font-size:15px}
.chk input{width:20px;height:20px;margin-top:4px;flex:none;accent-color:var(--accent)}
.hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
.refwho{text-align:center;font-weight:700;background:#fff;border:2px dashed var(--ink);border-radius:12px;padding:8px 12px;margin:0 0 12px}
button{display:block;width:100%;margin:22px 0 0;font:inherit;font-weight:900;font-size:18px;color:#fff;background:var(--accent);border:2px solid var(--ink);border-radius:999px;padding:14px;cursor:pointer;box-shadow:4px 4px 0 var(--ink)}
button:disabled{opacity:.6;cursor:wait}
.err{color:var(--ng);font-weight:700;margin:12px 0 0}
.note{font-size:13px;color:var(--ink-soft);margin:10px 0 0}
.done{text-align:center}
.done b{font-size:20px}
a{color:#C2410C}
.foot{font-size:12.5px;color:var(--ink-soft);text-align:center;margin-top:28px}
</style>
</head>
<body>
<div class="wrap">
<span class="tag">お申込み</span>
<h1 id="h1">お申込み</h1>
<p class="lead">商品を選んでください。クレジットカードの一括でお支払いいただけます。お支払いのあと、すぐにお使いいただけます。分割払い・リボ払いをご希望の方は、お使いのカード会社のサービスをご利用ください（回数・手数料はカード会社の決まりによります）。</p>

<div id="done" class="card done" hidden>
<p><b>お申込みありがとうございます。</b></p>
<p>お支払いを確認しました。お使いいただくためのご案内を、メールでお送りしました。<br>届かないときは、迷惑メールのフォルダもご覧ください。</p>
</div>

<div id="main">
<form class="card" id="f" novalidate>
<h2>お申込み</h2>
<p class="refwho" data-ref-who hidden></p>
<label>商品<select name="item" id="item"><option value="">読み込んでいます…</option></select></label>
<label id="nRow">お支払いの回数<select name="n" id="n"></select></label>
<table id="sched" aria-live="polite"></table>
<p class="note" id="schedNote"></p>
<label>お名前<input type="text" name="name" autocomplete="name" required></label>
<label>メールアドレス<span class="sub">ご案内をこちらにお送りします</span><input type="email" name="email" autocomplete="email" required></label>
<label data-ref-row>ご紹介者<span class="sub">ご紹介でお知りになった方は、その方を選んでください（任意）</span><input type="text" name="referrer" autocomplete="off"></label>
<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off">
<label class="chk"><input type="checkbox" name="agree"><span id="termsRow">商品を選ぶと、その商品のご利用規約がここに出ます</span></label>
<label class="chk" id="splitRow"><input type="checkbox" name="split"><span id="splitText">分割払いで、1回目を今日、2回目からは毎月同じカードから自動でお支払いすることに同意します（途中でやめても、残りのお支払いは必要です）</span></label>
<label class="chk"><input type="checkbox" name="cost"><span>AI など外部サービスの利用料は、商品の代金とは別に、私の契約でかかることを理解しました</span></label>
<button type="submit" id="go">カードのお支払いへ進む</button>
<p class="err" id="err" hidden></p>
<p class="note">お支払いは Stripe の画面で行います。カードの情報はリミーには届きません。</p>
</form>
</div>

<p class="note" style="text-align:center">止まらない投稿（インスタ＆スレッズ 自動投稿）は、<a id="postLink" href="/post/apply/">専用の申込書</a>からお申し込みください。</p>
<p class="foot">株式会社リミー</p>
</div>
<script src="/kit/ref.js"></script>
<script>
(function(){
  var API = "__API__", DEF_ITEM = "__ITEM__", DEF_N = "__N__";
  if (/[?&]done=1/.test(location.search)) { document.getElementById('done').hidden = false; document.getElementById('main').hidden = true; return; }
  var q = new URLSearchParams(location.search);
  var f = document.getElementById('f'), go = document.getElementById('go'), err = document.getElementById('err');
  var selI = document.getElementById('item'), selN = document.getElementById('n'), ITEMS = [];
  function yen(n){ return Number(n).toLocaleString('ja-JP') + '円'; }
  function cur(){ for (var i = 0; i < ITEMS.length; i++) if (ITEMS[i].key === selI.value) return ITEMS[i]; return null; }
  function draw(){
    var it = cur(), n = parseInt(selN.value, 10), t = document.getElementById('sched');
    if (!it || !n) { t.innerHTML = ''; document.getElementById('termsRow').textContent = '商品を選ぶと、その商品のご利用規約がここに出ます'; document.getElementById('h1').textContent = 'お申込み'; return; }
    var each = Math.floor(it.total / n), first = it.total - each * (n - 1), rows = '';
    if (n === 1) rows = '<tr><td>一括（今日・お申込みのとき）</td><td>' + yen(it.total) + '</td></tr>';
    else for (var i = 1; i <= n; i++) rows += '<tr><td>' + i + '回目（' + (i === 1 ? '今日・お申込みのとき' : (i - 1) + 'か月後・自動') + '）</td><td>' + yen(i === 1 ? first : each) + '</td></tr>';
    document.getElementById('splitRow').hidden = n === 1;
    t.innerHTML = rows + '<tr class="sum"><td>合計（税込）</td><td>' + yen(it.total) + '</td></tr>';
    document.getElementById('schedNote').textContent = n === 1 ? '' : n + '回目のあとは自動で止まり、それ以上のお支払いはありません。一括でお支払いの場合と、中身も合計も同じです。';
    document.getElementById('termsRow').innerHTML = '「' + it.name.replace(/[<>&]/g, '') + '」の<a href="' + it.terms + '" target="_blank" rel="noopener">ご利用規約（特定商取引法に基づく表記つき）</a>に同意します';
    document.getElementById('h1').textContent = it.name;
    document.getElementById('splitText').textContent = n + '回払いで、1回目 ' + yen(first) + ' を今日、2回目から毎月 ' + yen(each) + ' を同じカードから自動でお支払いすることに同意します（途中でやめても、残りのお支払いは必要です）';
  }
  fetch(API + '/info').then(function(r){ return r.json(); }).then(function(d){
    ITEMS = d.items || [];
    selI.innerHTML = '<option value="">選んでください</option>' + ITEMS.map(function(i){ return '<option value="' + i.key + '">' + i.name + '（' + yen(i.total) + '）</option>'; }).join('');
    var ns = ''; for (var k = d.min; k <= d.max; k++) ns += '<option value="' + k + '">' + (k === 1 ? '1回（一括）' : k + '回（分割）') + '</option>';
    selN.innerHTML = ns;
    document.getElementById('nRow').hidden = d.max <= 1;
    var wi = q.get('item') || DEF_ITEM, wn = q.get('n') || DEF_N || '1';
    try { var r = window.remeRef ? window.remeRef() : ''; if (r) document.getElementById('postLink').href = '/post/apply/?ref=' + encodeURIComponent(r); } catch (e) {}
    if (wi) selI.value = wi;
    if (wn) selN.value = wn;
    if (!selN.value) selN.value = String(d.min);
    draw();
  }).catch(function(){ selI.innerHTML = '<option value="">読み込めませんでした。少し置いて開き直してください</option>'; });
  selI.addEventListener('change', draw); selN.addEventListener('change', draw);
  function fail(m){ err.textContent = m; err.hidden = false; go.disabled = false; go.textContent = 'カードのお支払いへ進む'; }
  f.addEventListener('submit', function(e){
    e.preventDefault(); err.hidden = true;
    if (!cur()) return fail('商品を選んでください');
    if (!f.name.value.trim()) return fail('「お名前」を入れてください');
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(f.email.value.trim())) return fail('メールアドレスを確かめてください');
    if (!f.agree.checked) return fail('ご利用規約への同意にチェックを入れてください');
    if (parseInt(selN.value, 10) > 1 && !f.split.checked) return fail('分割払いのお約束にチェックを入れてください');
    if (!f.cost.checked) return fail('外部サービスの利用料の確認にチェックを入れてください');
    go.disabled = true; go.textContent = 'お支払いの画面を開いています…';
    fetch(API + '/buy', { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ item: selI.value, n: selN.value, name: f.name.value, email: f.email.value, agree: true, agreeSplit: f.split.checked, agreeCost: true, website: f.website.value, ref: (window.remeRef ? window.remeRef() : ''), referrer: f.referrer.value, page: location.origin + location.pathname }) })
      .then(function(r){ return r.json(); })
      .then(function(d){ if (d.checkoutUrl) location.href = d.checkoutUrl; else fail(d.error || 'うまく送れませんでした。もう一度お試しください。'); })
      .catch(function(){ fail('通信がうまくいきませんでした。もう一度お試しください。'); });
  });
})();
</script>
</body>
</html>
'''


def main():
    for path, item, n in PAGES:
        d = os.path.join(ROOT, path)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(HTML.replace('__API__', API).replace('__ITEM__', item).replace('__N__', n))
        print('wrote', path)


if __name__ == '__main__':
    main()

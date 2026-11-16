"""そのまま使えるAIプロンプト（全部＋更新1年・66,000円）の 2回払いの申込書（非公開）。

2026-11-16 社長「66000円の方を2回払いで購入して欲しいので、その申込書を作って」。
- 出力：kit/prompt/split-h7q3k/index.html（noindex・どこからもリンクしない・sitemap に載せない）
- 受け口：shinomiho-line Worker の /kit/prompt2/buy（src/prompt2.js）。カードで毎月 33,000円 × 2回、2回目のあとは自動で止まる
- 紹介：/kit/ref.js が ?ref= を覚えて送る（全商品の販売パートナー）

python3 _build/build_prompt_split.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'split-h7q3k'
API = 'https://shinomiho-line.remeops.workers.dev/kit/prompt2'
TERMS = '/kit/prompt/terms/'

HTML = '''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>お申込み（2回払い）｜そのまま使えるAIプロンプト</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">
<style>
:root{--ink:#1F2A44;--ink-soft:#56607A;--bg:#EEF2FB;--card:#fff;--line:#D3DCF0;--accent:#3457C8;--ng:#C0392B}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Hiragino Sans",sans-serif;font-size:16px;line-height:1.8;padding:32px max(16px,env(safe-area-inset-right,0px)) 64px max(16px,env(safe-area-inset-left,0px))}
.wrap{max-width:640px;margin:0 auto}
.tag{display:inline-block;background:var(--ink);color:#fff;font-weight:700;font-size:13px;border-radius:999px;padding:3px 14px}
h1{font-size:26px;line-height:1.45;margin:12px 0 8px;font-weight:900;text-wrap:balance}
.lead{color:var(--ink-soft);margin:0 0 20px}
.card{background:var(--card);border:2px solid var(--ink);border-radius:18px;padding:22px 20px;margin:0 0 18px;box-shadow:5px 5px 0 var(--ink)}
.card h2{font-size:18px;margin:0 0 10px}
table{width:100%;border-collapse:collapse;font-size:15px}
td{padding:8px 4px;border-bottom:1px dashed var(--line);vertical-align:top}
td:last-child{text-align:right;font-weight:700;white-space:nowrap}
tr.sum td{border-bottom:0;font-size:17px;font-weight:900}
ul{margin:0;padding-left:1.2em}
li{margin:4px 0}
label{display:block;font-weight:700;margin:14px 0 4px}
input[type=text],input[type=email]{width:100%;font:inherit;padding:12px 14px;border:2px solid var(--ink);border-radius:12px;background:#fff;color:var(--ink)}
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
a{color:var(--accent)}
.foot{font-size:12.5px;color:var(--ink-soft);text-align:center;margin-top:28px}
</style>
</head>
<body>
<div class="wrap">
<span class="tag">お申込み（2回払い）</span>
<h1>そのまま使えるAIプロンプト<br>全部＋更新1年</h1>
<p class="lead">66,000円（税込）を、2回に分けてカードでお支払いいただけます。1回目のお支払いのあと、すぐに全部お使いいただけます。</p>

<div id="done" class="card done" hidden>
<p><b>お申込みありがとうございます。</b></p>
<p>1回目のお支払いを確認しました。AIプロンプトのページと合言葉を、メールでお送りしました。<br>届かないときは、迷惑メールのフォルダもご覧ください。</p>
</div>

<div id="main">
<div class="card">
<h2>お支払い</h2>
<table>
<tr><td>1回目（今日・お申込みのとき）</td><td>33,000円</td></tr>
<tr><td>2回目（1か月後・同じカードから自動）</td><td>33,000円</td></tr>
<tr class="sum"><td>合計（税込）</td><td>66,000円</td></tr>
</table>
<p class="note">3回目以降のお支払いはありません。2回目のあと、自動で止まります。一括でお支払いの場合と、中身も金額も同じです。</p>
</div>

<div class="card">
<h2>中身</h2>
<ul>
<li>AIプロンプト全部（芯の20本を含む）を、専用ページでお使いいただけます</li>
<li>お申込みから1年間、直しと新しいプロンプトの追加をお届けします</li>
<li>AI（Claude・ChatGPT など）の利用料は、お客さまのご契約です</li>
</ul>
</div>

<form class="card" id="f" novalidate>
<h2>お申込み</h2>
<p class="refwho" data-ref-who hidden></p>
<label>お名前<input type="text" name="name" autocomplete="name" required></label>
<label>メールアドレス<span class="sub">ページと合言葉をこちらにお送りします</span><input type="email" name="email" autocomplete="email" required></label>
<label data-ref-row>ご紹介者<span class="sub">ご紹介でお知りになった方は、その方のお名前を（任意）</span><input type="text" name="referrer" autocomplete="off"></label>
<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off">
<label class="chk"><input type="checkbox" name="agree"><span><a href="__TERMS__" target="_blank" rel="noopener">ご利用規約</a>に同意します</span></label>
<label class="chk"><input type="checkbox" name="split"><span>2回払いで、1回目 33,000円を今日、2回目 33,000円を1か月後に同じカードから自動でお支払いすることに同意します（途中でやめても、2回目のお支払いは必要です）</span></label>
<button type="submit" id="go">カードのお支払いへ進む</button>
<p class="err" id="err" hidden></p>
<p class="note">お支払いは Stripe の画面で行います。カードの情報はリミーには届きません。</p>
</form>
</div>

<p class="foot">株式会社リミー　｜　<a href="__TERMS__" target="_blank" rel="noopener">ご利用規約・特定商取引法に基づく表記</a></p>
</div>
<script src="/kit/ref.js"></script>
<script>
(function(){
  var API = "__API__";
  if (/[?&]done=1/.test(location.search)) { document.getElementById('done').hidden = false; document.getElementById('main').hidden = true; return; }
  var f = document.getElementById('f'), go = document.getElementById('go'), err = document.getElementById('err');
  function fail(m){ err.textContent = m; err.hidden = false; go.disabled = false; go.textContent = 'カードのお支払いへ進む'; }
  f.addEventListener('submit', function(e){
    e.preventDefault(); err.hidden = true;
    if (!f.name.value.trim()) return fail('「お名前」を入れてください');
    if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(f.email.value.trim())) return fail('メールアドレスを確かめてください');
    if (!f.agree.checked) return fail('ご利用規約への同意にチェックを入れてください');
    if (!f.split.checked) return fail('2回払いのお約束にチェックを入れてください');
    go.disabled = true; go.textContent = 'お支払いの画面を開いています…';
    fetch(API + '/buy', { method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ name: f.name.value, email: f.email.value, agree: true, agreeSplit: true, website: f.website.value, ref: (window.remeRef ? window.remeRef() : ''), referrer: f.referrer.value }) })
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
    d = os.path.join(ROOT, 'kit', 'prompt', SLUG)
    os.makedirs(d, exist_ok=True)
    html = HTML.replace('__API__', API).replace('__TERMS__', TERMS)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    print('wrote', os.path.join(d, 'index.html'))


if __name__ == '__main__':
    main()

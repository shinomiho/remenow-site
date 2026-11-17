# -*- coding: utf-8 -*-
"""リミー 販売パートナー（全商品・紹介報酬30％）の覚書・登録・マニュアルのページを生成する（2026-11-16）。

  python3 _build/build_partner_all.py      （どこからでも）

原本は ~/remenow-docs/hanbai-partner/01_販売パートナー覚書.md（第1部＝覚書、第2部＝マニュアル）。
直すときは原本の md を直し、版（日付）を上げてから実行する。HTML を直接直さない。
受け口は shinomiho-line Worker の src/partner.js（ALL：版・URL・PDF の名前を合わせる。POST /post/partner/join に program: 'all'）。

  partner/<SLUG>/            … ご案内＋覚書の全文＋同意して登録（パートナーにだけ渡す。どこからもリンクしない）
  partner/<SLUG>/oboegaki/   … 覚書だけ（PDF の元）
  partner/<SLUG>/manual/     … 販売パートナーマニュアル（?c=紹介コード で、商品ごとの紹介リンクがその人専用になる）
すべて noindex。止まらない投稿だけのパートナー（post/partner/pt-r8w3k/）とは別。
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_100nen_legal import section, md_to_html, CHROME  # noqa: E402
from build_post_legal import page, COMMON_JS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.expanduser('~/remenow-docs/hanbai-partner/01_販売パートナー覚書.md')
SLUG = 'pa-v6n2hq'
VERSION = '2026-11-16'
PDF = f'partner/{SLUG}/oboegaki_{VERSION}.pdf'

# 紹介リンクを渡す商品（Worker の ALL_LINKS と同じ並び。販売を始めた商品はここと Worker の両方に足す）
LINKS = [
    ('止まらない投稿（インスタ＆スレッズ 自動投稿）', 'https://remenow.tokyo/post/'),
    ('止まらない配信（LINE 自動配信）', 'https://remenow.tokyo/kit/line/'),
    ('止まらない動画（自分の声で動画）', 'https://remenow.tokyo/kit/douga/'),
    ('まとめて告知', 'https://remenow.tokyo/kit/kokuchi/'),
    ('止まらない3点セット（投稿・配信・動画）', 'https://remenow.tokyo/kit/set3/'),
    ('めんどくさがり屋さんのCS', 'https://remenow.tokyo/cs/'),
    ('そのまま使えるAIプロンプト', 'https://remenow.tokyo/kit/prompt/'),
]
# パートナーが送る申込書（全商品・一括も分割も。Worker の ALL_FORM と同じ）。上の LINKS は商品の説明ページ
FORM = 'https://remenow.tokyo/kit/bunkatsu-r4m8t/'

TITLE = 'リミー 販売パートナー'
FOOT_FIX = lambda h: h.replace('<a href="../../post/">止まらない投稿</a><a href="../../post/terms/">ご利用規約</a>', '<a href="../../shien.html">個人事業のご支援</a>').replace('<a href="../../../post/">止まらない投稿</a><a href="../../../post/terms/">ご利用規約</a>', '<a href="../../../shien.html">個人事業のご支援</a>')


def build_join(memo):
    links = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{n}</a></li>' for n, u in LINKS)
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">PARTNER</p>
<h1>リミー<br>販売パートナーのご案内</h1>
<p class="lead">リミーの個人向けの商品を、知り合いやお客さまに紹介・販売していただく取り組みです。<b>全商品、お客さまのお支払いの30％</b>をお支払いします。このページで、<b>確かめる → 登録</b>まで進めます。</p></div></header>
<main><div class="wrap">
<div id="formbox">
<div class="card">
<p class="eyebrow" style="margin:0 0 8px">覚書のポイント</p>
<ul class="key">
<li>対象は、remenow.tokyo の販売ページから買える<b>個人向けの商品すべて</b>（これから出る商品も対象）</li>
<li>報酬は、お客さまの最初のお支払いの<b>30％</b>。お客さま1人・1商品につき1回（例：39,800円のキットで <b>11,940円</b>、3点セット 99,800円で <b>29,940円</b>）</li>
<li>支払いは、お客さまのお支払いを確認した月の<b>翌月末まで</b>に振込（手数料はリミー）</li>
<li>お客さまの申込は、リミーの<b>共通の申込書</b>から（どの商品ページの「申し込む」からも開きます）。「ご紹介者」であなたを選んでもらうと、あなたのご紹介として記録されます。ご契約と代金の受け取りはリミー</li>
<li>サポートはお支払いから<b>30日</b>。まずはお客さまを公式LINE「しのみほ」の<b>チャットボット</b>（「相談」）へご案内。どうしても解決しないときは少し相談に乗っていただき、それでも解決しなければ<b>リミーへつなぐ</b>だけ。設定の代行やノルマはありません</li>
<li>ご自身のお買い物、2か月目以降の月額、乗り換え・買い直しは報酬の対象外</li>
<li>やめたいときは、いつでもひと言で。やめる日までのお申込みの報酬はお支払い</li>
</ul>
</div>
<h2>いま紹介できる商品</h2>
<ul>{links}</ul>
<p class="hint">登録すると、あなたのパートナー番号（No.001 など）と、お客さまへの案内のしかたがメールで届きます。</p>

<h2 id="memo">覚書の全文</h2>
<div class="legal">{memo}</div>
<p class="hint">PDF：<a href="oboegaki_{VERSION}.pdf" target="_blank" rel="noopener">覚書（{VERSION} 版）</a>。同意のあと、控えをメールでもお送りします。</p>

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
<div class="row"><label class="agree"><input type="checkbox" id="agree"><span>上の「リミー 販売パートナーに関する覚書」（{VERSION} 版）と<a href="../../privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>を読み、同意します。</span></label></div>
<button class="go" type="submit" id="go">覚書に同意して登録する</button>
<p class="msg" id="msg" role="alert"></p>
</form>
</div>

<div id="done" class="card" hidden>
<h2 style="margin-top:0">ご登録ありがとうございます</h2>
<p>覚書の控え（PDF）・申込書の控え・お客さまへの案内のしかたを、<b>1通のメールにまとめて</b>お送りしました。</p>
<p class="refbox">メールは <b>post@mail.remenow.tokyo</b>（しのみほ（リミー））から届きます。数分たっても見当たらないときは、<b>迷惑メールのフォルダ</b>を見てください。</p>
<h3>お客さまに送る申込書（これ1つ）</h3>
<div id="form1"></div>
<p class="hint">お客さまが商品と回数（一括、または2〜6回の分割）をプルダウンで選んで申し込みます。申込書の「ご紹介者」で <b id="mylabel">あなたのお名前</b> を選んでもらってください。お支払いの合計の30％が報酬になります。</p>
<h3>商品の説明ページ（先に見せたいとき）</h3>
<div id="links"></div>
<p><a id="manLink" href="manual/">販売パートナーマニュアル</a>（紹介文の例・よくある質問）</p>
</div>
</div></main>'''
    script = '''<script>
(function(){''' + COMMON_JS + '''
  var f = document.getElementById('f'), msg = document.getElementById('msg'), go = document.getElementById('go');
  var KEYS = ['name','kana','email','phone','address','instagram','line','bank','branch','acctType','acctNo','holder','invoiceNo','note','website'];
  var NEED = {name:'お名前', kana:'ふりがな', email:'メールアドレス', phone:'電話番号', address:'ご住所', bank:'銀行名', branch:'支店名', acctNo:'口座番号', holder:'口座名義'};
  f.addEventListener('submit', function(e){
    e.preventDefault(); msg.textContent = '';
    var d = { program: 'all' }; KEYS.forEach(function(k){ d[k] = document.getElementById(k).value.trim(); });
    d.agree = document.getElementById('agree').checked;
    for (var k in NEED) { if (!d[k]) { msg.textContent = '「' + NEED[k] + '」を入力してください。'; return; } }
    if (!d.agree) { msg.textContent = '覚書への同意にチェックを入れてください。'; return; }
    go.disabled = true; go.textContent = '送信しています…';
    post('/post/partner/join', d).then(function(j){
      document.getElementById('links').innerHTML = (j.links || []).map(function(x){
        return '<p style="margin:10px 0 2px;font-weight:700">' + esc(x[0]) + '</p><div class="link"><code>' + esc(x[1]) + '</code><button type="button" class="cpy">コピー</button></div>';
      }).join('');
      if (j.label) document.getElementById('mylabel').textContent = j.label;
      if (j.form) document.getElementById('form1').innerHTML = '<div class="link"><code>' + esc(j.form) + '</code><button type="button" class="cpy">コピー</button></div>';
      if (j.manual) document.getElementById('manLink').href = j.manual;
      document.getElementById('formbox').hidden = true; document.getElementById('done').hidden = false; window.scrollTo(0, 0);
    }).catch(function(err){ msg.textContent = err.message; go.disabled = false; go.textContent = '覚書に同意して登録する'; });
  });
  document.addEventListener('click', function(e){
    var b = e.target.closest('.cpy'); if (!b) return;
    var t = b.previousElementSibling.textContent;
    (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function(){ b.textContent = 'コピーしました'; }, function(){});
  });
})();
</script>'''
    return FOOT_FIX(page(f'販売パートナーのご案内｜リミー', 'リミー 販売パートナーのご案内・覚書・登録。', body, script, depth=2))


def build_memo(memo):
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">PARTNER</p><h1>リミー 販売パートナーに関する覚書</h1><p class="lead">{VERSION} 版</p></div></header>
<main><div class="wrap">{memo}</div></main>'''
    return page('販売パートナー覚書｜リミー', 'リミー 販売パートナーに関する覚書。', body, '', depth=3, footer=False)


def build_manual(man):
    links = ''.join(f'<li><b>{n}</b><br><a class="ulink" data-u="{u}" href="{u}" target="_blank" rel="noopener">{u}</a></li>' for n, u in LINKS)
    body = f'''<header class="top"><div class="wrap"><p class="eyebrow">PARTNER MANUAL</p><h1>リミー<br>販売パートナーマニュアル</h1>
<p class="lead" id="who">お客さまには、下の申込書か商品ページを送ってください。申込書の「ご紹介者」であなたを選んでもらうと、あなたのご紹介として記録されます。</p></div></header>
<main class="manual"><div class="wrap">
<h2>お客さまに送る申込書（これ1つ）</h2>
<ul><li><b>お申込み（全商品・一括も分割も）</b><br><a class="ulink" data-u="{FORM}" href="{FORM}" target="_blank" rel="noopener">{FORM}</a></li></ul>
<p class="hint">お客さまが商品と回数（一括、または2〜6回の分割）をプルダウンで選びます。「ご紹介者」であなた（No.001 木名瀬さん のような名前）を選んでもらうと、あなたのご紹介として自動で記録されます。どのパートナーも、しのみほの直販も同じ申込書です。分割でも、報酬は合計の30％（一括と同じ額）です。</p>
<h2>商品の説明ページ（先に見せたいとき）</h2>
<ul>{links}</ul>
<p class="hint">リンクを長押し・右クリックでコピーして、お客さまに送れます。ご自身では買わないでください（ご自身のお買い物は報酬の対象外です）。</p>
<h2>報酬</h2>
<p>申込書の「ご紹介者」であなたが選ばれた（または、以前お渡しした紹介リンクから買った）お客さまの、最初のお支払いの <b>30％</b> を、お客さま1人・1商品につき1回、お支払いを確認した月の翌月末までに振り込みます。</p>
{man}
<p class="lead" style="font-size:14px;margin-top:24px">覚書の全文：<a href="../">販売パートナーのご案内と覚書</a>　連絡先：miho.shinohe@remenow.com（登録メールに返信でも届きます）</p>
</div></main>'''
    script = '''<script>
(function(){
  var c = (new URLSearchParams(location.search).get('c') || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  if (!c) return;
  fetch('https://shinomiho-line.remeops.workers.dev/post/ref?code=' + encodeURIComponent(c)).then(function(r){ return r.json(); }).then(function(j){
    if (!j.ok || !j.all) return;
    document.getElementById('who').textContent = j.name + ' さんのマニュアルです。お客さまには下の申込書か商品ページを送り、申込書の「ご紹介者」で「' + (j.label ? j.label + ' ' : '') + j.name + 'さん」を選んでもらってください。';
  }).catch(function(){});
})();
</script>'''
    return FOOT_FIX(page('販売パートナーマニュアル｜リミー', 'リミー 販売パートナーマニュアル。', body, script, depth=3))


def main():
    src = open(SRC, encoding='utf-8').read()
    memo = md_to_html(section(src, '第1部'))
    man = md_to_html(section(src, '第2部'))
    pages = {
        f'partner/{SLUG}': build_join(memo),
        f'partner/{SLUG}/oboegaki': build_memo(memo),
        f'partner/{SLUG}/manual': build_manual(man),
    }
    for sub, content in pages.items():
        d = os.path.join(ROOT, sub)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as fh:
            fh.write(content)
        print('生成:', f'{sub}/index.html')
    # 2026-11-17 社長「パートナーに渡すのはご支援9つのチラシだけ。契約後のキットに含めて」：remenow-docs の flyer-shien の最新を、ここに写す
    #   家庭用 chirashi.pdf（A4）と、ラクスルなど印刷所への入稿用 chirashi_nyuko.pdf（四方3mmの塗り足し）。チラシを作り直したらこれも走らせる
    import shutil
    for src_name, dst_name in (('flyer_flyer.pdf', 'chirashi.pdf'), ('flyer_flyer_nuritashi.pdf', 'chirashi_nyuko.pdf')):
        f = os.path.expanduser(f'~/remenow-docs/flyer-shien/{src_name}')
        if os.path.exists(f):
            shutil.copyfile(f, os.path.join(ROOT, f'partner/{SLUG}', dst_name)); print('写し:', f'partner/{SLUG}/{dst_name}')
    pdf = os.path.join(ROOT, PDF)
    if os.path.exists(pdf):
        print('あり（同じ版なので作り直さない）:', PDF)
        return
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=5000',
                    f'--print-to-pdf={pdf}', f'file://{os.path.join(ROOT, f"partner/{SLUG}/oboegaki", "index.html")}'], check=True, capture_output=True)
    print('生成:', PDF, os.path.getsize(pdf), 'bytes')


if __name__ == '__main__':
    main()

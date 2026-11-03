# -*- coding: utf-8 -*-
"""リミー（to-B）の申込ページを生成する。

  python3 _build/build_apply.py      （リポジトリ直下で）

- 出力：apply/index.html（noindex。sitemap に載せない。面談のあとに URL を渡す）
- 契約の形：申込ページ → サービス利用契約書に電子署名（GMOサイン）→ 請求書。契約書に無い事項は利用規約（terms.html）
- 送り先：belong-workers の /public/apply（リミー本体 remee テナント）。受付→控えメール→本人が管理画面で「契約を確定」→
  freee 請求書＋契約成立メール→招待メール。設計は ~/remenow-docs/limee-ai-diagnosis/13_設計_申込から入金まで.md
- 料金表は belong-workers/src/gas/lib/plans.ts と同じ値にする（金額を変えるときは両方）
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pages import head, NAV, FOOTER, COMPANY  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://belong-workers.remeops.workers.dev'
TERMS_VERSION = '2026-10-13'
INITIAL_FEE = 150000

BANDS = [('s20', '〜20名'), ('s100', '21〜100名'), ('s300', '101〜300名'), ('s1000', '301〜1,000名'), ('s3000', '1,001〜3,000名'), ('over', '3,001名〜')]
# 税抜。None はお見積り
PLANS = [
    ('starter_early', 'スターター（先行枠）', '診断1回＋90日間の改善フォロー＋結果報告会。先着5社。本契約に進まれた場合、初回のご請求に充当します。', 'once', False, {'flat': 150000}),
    ('starter', 'スターター', '診断1回＋90日間の改善フォロー＋結果報告会。本契約に進まれた場合、初回のご請求に充当します。', 'once', False, {'flat': 450000}),
    ('semi', '本契約・年2回計測', '半年ごとに全社員を計測。最低契約期間1年・以後自動更新。', 'year', True, {'s100': 960000, 's300': 1680000, 's1000': 2880000}),
    ('quarter', '本契約・年4回計測（推奨）', '90日ごとに全社員を計測。打ち手の効果を次の計測で確かめられます。最低契約期間1年・以後自動更新。', 'year', True, {'s20': 960000, 's100': 1800000, 's300': 3000000, 's1000': 4200000, 's3000': 6000000}),
    ('monthly', '本契約・年4回計測（月払い）', '上と同じ内容を月払いで。最低契約期間1年。毎月1日に前月分の請求書をお送りします。', 'month', True, {'s20': 80000, 's100': 150000, 's300': 250000, 's1000': 350000, 's3000': 500000}),
]


def yen(n):
    return f'{n:,}円'


def plan_json():
    import json
    out = {}
    for pid, label, desc, unit, init, price in PLANS:
        out[pid] = {'label': label, 'unit': unit, 'initialFee': INITIAL_FEE if init else 0, 'flat': price.get('flat'), 'byBand': {k: v for k, v in price.items() if k != 'flat'}}
    return json.dumps(out, ensure_ascii=False)


def price_table():
    rows = ''
    for bid, blabel in BANDS:
        cells = ''
        for pid, label, desc, unit, init, price in PLANS[2:]:
            v = price.get(bid)
            cells += f'<td>{yen(v) + ("／月" if unit == "month" else "")}</td>' if v else '<td class="q">お見積り</td>'
        rows += f'<tr><th>{blabel}</th>{cells}</tr>'
    return f'''<div class="tbl"><table>
<thead><tr><th>従業員規模</th><th>年2回計測</th><th>年4回計測（推奨）</th><th>年4回・月払い</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p class="src">金額は税抜。本契約には初期費用 {yen(INITIAL_FEE)}（税抜・1回のみ）がかかります。スターターは {yen(150000)}（先行枠・先着5社）または {yen(450000)}。「お見積り」の組み合わせは、お申込み後に金額をご連絡してから契約成立とします。</p>'''


STYLE = '''
<style>
.apply-wrap{max-width:760px;margin:0 auto;padding:0 24px}
.apply-wrap h2{font-size:20px;margin:40px 0 14px}
.apply-wrap .step{display:flex;gap:14px;margin:0 0 12px;font-size:15px}
.apply-wrap .step b{flex:none;width:28px;height:28px;border-radius:50%;background:var(--navy);color:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:13px;margin-top:4px}
.tbl{overflow-x:auto;margin:14px 0 6px}
.tbl table{border-collapse:collapse;width:100%;font-size:14px;min-width:560px}
.tbl th,.tbl td{border:1px solid var(--line);padding:9px 10px;text-align:right;white-space:nowrap}
.tbl thead th{background:var(--soft);text-align:center;font-weight:700}
.tbl tbody th{text-align:left;background:var(--soft);font-weight:700}
.tbl td.q{color:var(--muted);font-weight:400}
form .row{margin:0 0 18px}
form .lb{display:block;font-weight:700;font-size:14px;margin:0 0 6px}
.req,.opt{display:inline-block;font-size:11px;font-weight:700;padding:1px 7px;border-radius:99px;margin-left:8px;vertical-align:middle}
.req{background:#FDECEC;color:#B23A3A}.opt{background:var(--soft);color:var(--muted)}
input[type=text],input[type=email],input[type=tel],input[type=number],textarea,select{width:100%;font:inherit;font-size:16px;padding:11px 12px;border:1px solid var(--line);border-radius:8px;background:#fff;color:var(--ink)}
textarea{min-height:110px;resize:vertical}
input:focus,textarea:focus,select:focus{outline:2px solid var(--accent);outline-offset:1px}
.hint{font-size:12px;color:var(--muted);margin:6px 0 0}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}
@media(max-width:600px){.grid2{grid-template-columns:1fr}}
.choice{display:flex;gap:12px;align-items:flex-start;border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:0 0 10px;cursor:pointer;background:#fff}
.choice:has(input:checked){border-color:var(--navy);box-shadow:0 0 0 2px rgba(45,45,107,.15)}
.choice input{margin-top:5px;flex:none;width:18px;height:18px;accent-color:var(--navy)}
.choice .t{font-weight:700}.choice .d{font-size:13px;color:var(--muted)}.choice .p{font-weight:700;color:var(--accent)}
.choice.off{opacity:.5;cursor:not-allowed}
.agree{display:flex;gap:12px;align-items:flex-start;font-size:14px;margin:0 0 12px}
.agree input{margin-top:5px;width:18px;height:18px;accent-color:var(--navy);flex:none}
.hp{position:absolute;left:-9999px;top:-9999px;height:0;overflow:hidden}
.err{background:#FDECEC;color:#B23A3A;border-radius:8px;padding:12px 14px;font-size:14px;margin:0 0 14px}
.done{background:var(--accent-soft);border-radius:12px;padding:24px 26px}
.done h2{margin-top:0}
.done dl{display:grid;grid-template-columns:auto 1fr;gap:6px 16px;font-size:15px;margin:12px 0}
.done dt{color:var(--muted)}
button.btn{border:0;cursor:pointer;font:inherit}
button.btn[disabled]{opacity:.6;cursor:wait}
.summary{background:var(--soft);border-radius:10px;padding:14px 18px;font-size:14px;margin:0 0 20px}
.summary b{color:var(--navy)}
</style>'''


def build():
    body = f'''
<div class="page-hero"><div class="wrap"><div class="eyebrow">APPLICATION</div><h1>リミー お申込み</h1><p>個別相談でご案内した内容で、お申込みいただくページです。入力は5分ほどです。</p></div></div>
<section><div class="apply-wrap">

<h2>お申込みから開始までの流れ</h2>
<div class="step"><b>1</b><div>このページで、プランと会社情報を入力して送信します。受付の控えがメールで届きます（この時点では契約は成立していません）。</div></div>
<div class="step"><b>2</b><div>当方が内容を確認し、2営業日以内に、電子契約サービス（GMOサイン）から「サービス利用契約書」の署名依頼メールをお送りします。内容をご確認のうえ、画面で署名してください。印刷・押印は不要です。<strong>双方の署名が完了した時点で契約成立</strong>です。</div></div>
<div class="step"><b>3</b><div>契約成立後、「ご契約成立のご案内」と、freee 請求書から請求書のメールが届きます。お支払期限は請求書発行月の翌月末日、銀行振込です。</div></div>
<div class="step"><b>4</b><div>続けて、企業登録のURLが入った「リミーを始める前に」のメールが届きます。登録は担当者1名・5分。最短2週間で計測が始まります。</div></div>

<h2>料金（税抜）</h2>
{price_table()}

<h2>お申込み内容</h2>
<div id="formbox">
<div id="err" class="err" hidden></div>
<form id="f" novalidate>

<div class="row"><span class="lb">プラン<span class="req">必須</span></span>
''' + ''.join(
        f'<label class="choice"{" id=\"earlyChoice\"" if pid == "starter_early" else ""}><input type="radio" name="plan" value="{pid}"><span><span class="t">{label}</span><br><span class="d">{desc}{" <span id=\"slots\"></span>" if pid == "starter_early" else ""}</span><br><span class="p js-price" data-plan="{pid}"></span></span></label>\n'
        for pid, label, desc, unit, init, price in PLANS
    ) + f'''
</div>

<div class="grid2">
<div class="row"><label class="lb" for="headcount">従業員数（正社員・契約社員の合計）<span class="req">必須</span></label><input type="number" id="headcount" name="headcount" min="1" inputmode="numeric" placeholder="例：120"><p class="hint" id="bandHint">人数から規模帯と料金が決まります。</p></div>
<div class="row"><label class="lb" for="start_month">開始のご希望<span class="opt">任意</span></label><input type="text" id="start_month" name="start_month" placeholder="例：2026年11月から"></div>
</div>

<div id="summary" class="summary" hidden></div>

<div class="grid2">
<div class="row"><label class="lb" for="company">会社名<span class="req">必須</span></label><input type="text" id="company" name="company" autocomplete="organization" placeholder="例：株式会社サンプル"></div>
<div class="row"><label class="lb" for="company_kana">会社名ふりがな<span class="opt">任意</span></label><input type="text" id="company_kana" name="company_kana"></div>
<div class="row"><label class="lb" for="department">部署<span class="opt">任意</span></label><input type="text" id="department" name="department" autocomplete="organization-title" placeholder="例：人事部"></div>
<div class="row"><label class="lb" for="contact_title">役職<span class="opt">任意</span></label><input type="text" id="contact_title" name="contact_title"></div>
<div class="row"><label class="lb" for="contact">ご担当者名<span class="req">必須</span></label><input type="text" id="contact" name="contact" autocomplete="name"></div>
<div class="row"><label class="lb" for="email">メールアドレス<span class="req">必須</span></label><input type="email" id="email" name="email" autocomplete="email"><p class="hint">受付の控え・契約成立のご案内・企業登録のURLをお送りします。</p></div>
<div class="row"><label class="lb" for="phone">電話番号<span class="req">必須</span></label><input type="tel" id="phone" name="phone" autocomplete="tel"></div>
<div class="row"><label class="lb" for="zip">郵便番号<span class="req">必須</span></label><input type="text" id="zip" name="zip" autocomplete="postal-code" inputmode="numeric" placeholder="例：170-0013"></div>
</div>
<div class="row"><label class="lb" for="address">所在地<span class="req">必須</span></label><input type="text" id="address" name="address" autocomplete="street-address" placeholder="都道府県から建物名まで"></div>

<div class="grid2">
<div class="row"><label class="lb" for="billing_name">請求書の宛名<span class="opt">任意</span></label><input type="text" id="billing_name" name="billing_name" placeholder="空欄なら会社名"></div>
<div class="row"><label class="lb" for="billing_email">請求書の送付先メール<span class="opt">任意</span></label><input type="email" id="billing_email" name="billing_email" placeholder="空欄ならご担当者のメール"></div>
</div>
<div class="row"><label class="lb" for="note">ご要望・連絡事項<span class="opt">任意</span></label><textarea id="note" name="note" placeholder="例：計測は部署単位で始めたい、請求書は月末締めにしてほしい、など"></textarea></div>

<div class="hp" aria-hidden="true"><label>website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>

<div class="row"><label class="agree"><input type="checkbox" id="agree" name="agree"><span><a href="../terms.html" target="_blank" rel="noopener">利用規約</a>（初年度は中途解約不可・2年目以降は30日前の通知で更新停止〈月払いは解約〉・支払済みの料金は返金なし・支払期限は請求書発行月の翌月末日）と<a href="../privacy.html" target="_blank" rel="noopener">プライバシーポリシー</a>を読み、同意して申し込みます。</span></label>
<label class="agree"><input type="checkbox" id="declare" name="declare"><span>当社および当社の役員は、<a href="../terms.html" target="_blank" rel="noopener">利用規約</a>第14条に定める反社会的勢力に該当せず、反社会的勢力と社会的に非難されるべき関係を有しないこと、および将来にわたっても該当しないことを表明し、確約します。</span></label></div>

<p><button type="submit" class="btn btn-primary" id="submitBtn">この内容で申し込む</button></p>
<p class="hint">送信すると受付の控えがメールで届きます。契約が成立するのは、電子契約サービスで双方の署名が完了した時点です。</p>
</form>
</div>

<div id="done" class="done" hidden>
<h2>お申込みを受け付けました</h2>
<p>ありがとうございます。受付の控えを <span id="doneEmail"></span> にお送りしました。</p>
<dl><dt>受付番号</dt><dd id="doneId"></dd><dt>プラン</dt><dd id="donePlan"></dd><dt>料金（税抜）</dt><dd id="donePrice"></dd></dl>
<h3>これからの流れ</h3>
<ol>
<li><strong>契約書への署名</strong>：2営業日以内に、電子契約サービス（GMOサイン）からサービス利用契約書の署名依頼をお送りします。画面で署名してください（押印・印刷は不要です）</li>
<li><strong>ご契約成立と請求書</strong>：署名が完了した時点で契約成立です。「ご契約成立のご案内」と、freee 請求書からのメールが届きます</li>
<li><strong>導入の流れの資料と登録URL</strong>：「始める前に」のメールで、導入の流れをまとめた1枚と企業登録のURLをお送りします。登録は担当者1名・5分です</li>
<li><strong>貴社専用の管理画面</strong>：登録が終わると、管理画面のURLとパスワードがメールで届きます。パスワードは再表示できないので保管してください</li>
<li><strong>スタートガイドと使い方の動画</strong>：管理画面を開くとスタートガイドが出ます。従業員の登録 → 診断URLの送信 → 使い方の動画（3本・約10分）</li>
</ol>
<p>届かないときは <a href="mailto:miho.shinohe@remenow.com">miho.shinohe@remenow.com</a> までご連絡ください。</p>
</div>

</div></section>
<script>
(function(){{
  var API = new URLSearchParams(location.search).get('api') || '{API}';
  var PLANS = {plan_json()};
  var BANDS = [['s20',1,20,'〜20名'],['s100',21,100,'21〜100名'],['s300',101,300,'101〜300名'],['s1000',301,1000,'301〜1,000名'],['s3000',1001,3000,'1,001〜3,000名'],['over',3001,1e12,'3,001名〜']];
  var f = document.getElementById('f'), err = document.getElementById('err');
  function yen(n){{ return n.toLocaleString('ja-JP') + '円'; }}
  function band(n){{ for (var i=0;i<BANDS.length;i++) if (n>=BANDS[i][1] && n<=BANDS[i][2]) return BANDS[i]; return BANDS[BANDS.length-1]; }}
  function priceOf(pid, b){{ var p = PLANS[pid]; if (p.flat) return p.flat; var v = p.byBand[b]; return v || null; }}
  function render(){{
    var n = parseInt(f.headcount.value, 10); var b = n > 0 ? band(n) : null;
    document.getElementById('bandHint').textContent = b ? '規模帯：' + b[3] : '人数から規模帯と料金が決まります。';
    document.querySelectorAll('.js-price').forEach(function(el){{
      var p = PLANS[el.dataset.plan]; var v = b ? priceOf(el.dataset.plan, b[0]) : (p.flat || null);
      var unit = p.unit === 'month' ? '／月' : p.unit === 'year' ? '／年' : '';
      el.textContent = v ? yen(v) + unit + (p.initialFee ? '＋初期費用 ' + yen(p.initialFee) : '') : (b ? 'お見積り' + (p.initialFee ? '＋初期費用 ' + yen(p.initialFee) : '') : '人数を入れると表示されます');
    }});
    var sel = f.querySelector('input[name=plan]:checked'); var box = document.getElementById('summary');
    if (sel && b) {{
      var p = PLANS[sel.value], v = priceOf(sel.value, b[0]);
      box.hidden = false;
      box.innerHTML = '<b>' + p.label + '</b>（' + b[3] + '）　' + (v ? '料金 ' + yen(v) + (p.unit==='month'?'／月':p.unit==='year'?'／年':'') : '料金はお見積り') + (p.initialFee ? '　＋　初期費用 ' + yen(p.initialFee) : '') + '　※税抜' + (v ? '　初回のご請求（税込）：' + yen(Math.floor(((p.initialFee||0) + v) * 1.1)) : '');
    }} else box.hidden = true;
  }}
  f.addEventListener('input', render); f.addEventListener('change', render); render();
  fetch(API + '/public/apply/slots').then(function(r){{ return r.json(); }}).then(function(j){{
    var s = document.getElementById('slots'), c = document.getElementById('earlyChoice');
    if (j.starterEarlyLeft > 0) s.textContent = '（残り ' + j.starterEarlyLeft + ' 社）';
    else {{ s.textContent = '（受付を終了しました）'; c.classList.add('off'); c.querySelector('input').disabled = true; }}
  }}).catch(function(){{}});
  f.addEventListener('submit', function(ev){{
    ev.preventDefault(); err.hidden = true;
    var d = {{}}; new FormData(f).forEach(function(v, k){{ d[k] = v; }});
    d.agree = f.agree.checked; d.declare = f.declare.checked; d.source = 'remenow.tokyo/apply';
    var need = [['plan','プラン'],['headcount','従業員数'],['company','会社名'],['contact','ご担当者名'],['email','メールアドレス'],['phone','電話番号'],['zip','郵便番号'],['address','所在地']];
    for (var i=0;i<need.length;i++) if (!d[need[i][0]]) return fail('「' + need[i][1] + '」を入れてください');
    if (!d.agree) return fail('利用規約とプライバシーポリシーへの同意が必要です');
    if (!d.declare) return fail('反社会的勢力でないことの表明にチェックを入れてください');
    var btn = document.getElementById('submitBtn'); btn.disabled = true; btn.textContent = '送信しています…';
    fetch(API + '/public/apply', {{ method:'POST', headers:{{'Content-Type':'application/json'}}, body: JSON.stringify(d) }})
      .then(function(r){{ return r.json().then(function(j){{ return {{ ok: r.ok, j: j }}; }}); }})
      .then(function(x){{
        if (!x.ok || !x.j.ok) return fail(x.j.error || '送信に失敗しました');
        var p = PLANS[d.plan], b = band(parseInt(d.headcount,10));
        document.getElementById('doneEmail').textContent = d.email;
        document.getElementById('doneId').textContent = x.j.id;
        document.getElementById('donePlan').textContent = x.j.planLabel || p.label;
        document.getElementById('donePrice').textContent = (x.j.amount ? yen(x.j.amount) + (p.unit==='month'?'／月':p.unit==='year'?'／年':'') : 'お見積り') + (x.j.initialFee ? '＋初期費用 ' + yen(x.j.initialFee) : '');
        document.getElementById('formbox').hidden = true; document.getElementById('done').hidden = false; window.scrollTo(0, 0);
      }})
      .catch(function(){{ fail('送信に失敗しました。時間をおいて、もう一度お試しください'); }});
    function fail(m){{ err.textContent = m; err.hidden = false; btn.disabled = false; btn.textContent = 'この内容で申し込む'; err.scrollIntoView({{behavior:'smooth', block:'center'}}); return false; }}
  }});
}})();
</script>
'''
    html = head(f'お申込み｜{COMPANY}', 'リミーのお申込みページ。個別相談でご案内した内容でお申込みいただけます。', 'apply/')
    # 限定公開：検索に載せない。サブフォルダなので相対パスを1つ上げる
    html = html.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"', 1)
    html = html.replace('href="favicon.png"', 'href="../favicon.png"').replace('href="site.css', 'href="../site.css')
    html = html.replace('</head>', STYLE + '\n</head>', 1)
    nav = NAV.replace('href="index.html"', 'href="../index.html"').replace('src="assets/', 'src="../assets/')
    for p in ('service', 'news', 'works', 'faq', 'representative', 'company', 'contact', 'privacy', 'terms', 'tokushoho', 'shien'):
        nav = nav.replace(f'href="{p}.html', f'href="../{p}.html')
    for d in ('reme', 'mei', '100nen', 'cs', 'post', 'kit'):
        nav = nav.replace(f'href="{d}/', f'href="../{d}/')
    footer = FOOTER.replace('href="index.html"', 'href="../index.html"').replace('src="assets/', 'src="../assets/')
    for p in ('service', 'news', 'works', 'faq', 'representative', 'company', 'contact', 'privacy', 'terms', 'tokushoho', 'shien'):
        footer = footer.replace(f'href="{p}.html', f'href="../{p}.html')
    for d in ('reme', 'mei', '100nen', 'cs', 'post', 'kit'):
        footer = footer.replace(f'href="{d}/', f'href="../{d}/')
    os.makedirs(os.path.join(ROOT, 'apply'), exist_ok=True)
    out = os.path.join(ROOT, 'apply', 'index.html')
    with open(out, 'w', encoding='utf-8') as fp:
        fp.write(html + nav + body + footer)
    print('wrote', out)


if __name__ == '__main__':
    build()

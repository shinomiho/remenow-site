/* 販売パートナーの紹介リンク（?ref=コード）を覚えて、購入のときに渡す（2026-11-16・全商品の販売パートナー 30％）。
   キットの購入ページ（_build/build_kits.py）とめんどくさがり屋さんのCS（cs/index.html）が読む。
   - ?ref= が来たら localStorage rpRef に残す（止まらない投稿の LP と同じ鍵。別の日に戻っても紹介として記録される）
   - 全商品のパートナーなら「〇〇さんからのご紹介です」を [data-ref-who] に出す
   - window.remeRef() で購入フォームが紹介コードを取る
   - Stripe の支払いリンク（プロンプト集）には client_reference_id として付ける（無ければ utm_source） */
(function () {
  var API = 'https://shinomiho-line.remeops.workers.dev';
  var q = new URLSearchParams(location.search);
  var r = (q.get('ref') || '').toLowerCase().replace(/[^a-z0-9]/g, '');
  try { if (r) localStorage.setItem('rpRef', r); else r = (localStorage.getItem('rpRef') || '').replace(/[^a-z0-9]/g, ''); } catch (_) {}
  // 2026-11-17：商品ページの「申し込む」は共通の申込書へ。紹介番号をリンクにも付けて引き継ぐ
  if (r) document.querySelectorAll('a[href*="/kit/bunkatsu-r4m8t/"]').forEach(function (a) {
    try { var u = new URL(a.href, location.href); u.searchParams.set('ref', r); a.href = u.toString(); } catch (_) {}
  });
  var cur = '';
  window.remeRef = function () { return cur; };
  function mark(code) {
    document.querySelectorAll('a[href^="https://buy.stripe.com/"]').forEach(function (a) {
      try { var u = new URL(a.href); if (code) u.searchParams.set('client_reference_id', code); a.href = u.toString(); } catch (_) {}
    });
  }
  // 2026-11-17 社長「選ぶ形にする」：申込書の「ご紹介者」を、手で書く欄から選ぶ欄に（No.001 木名瀬さん など）。
  //   値はパートナーの登録名。受け口（Worker）が名前で照らして紹介として記録する。書き間違いが起きない
  function picker() {
    document.querySelectorAll('input[name=referrer], input#referrer').forEach(function (inp) {
      var scope = inp.getAttribute('data-ref-scope') || 'all';
      fetch(API + '/post/partners?scope=' + scope).then(function (x) { return x.json(); }).then(function (j) {
        if (!j.ok || !j.list || !j.list.length) return;
        var sel = document.createElement('select');
        if (inp.name) sel.name = inp.name; if (inp.id) sel.id = inp.id;
        var cs = getComputedStyle(inp);
        ['width', 'fontFamily', 'fontSize', 'padding', 'border', 'borderRadius', 'marginTop', 'backgroundColor', 'color', 'boxSizing', 'display'].forEach(function (k) { sel.style[k] = cs[k]; });
        var esc = function (t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
        sel.innerHTML = '<option value="">いない・わからない</option>' + j.list.map(function (p) { return '<option value="' + esc(p.name) + '">' + esc(p.label) + '</option>'; }).join('');
        inp.parentNode.replaceChild(sel, inp);
      }).catch(function () {});
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', picker); else picker();
  var utm = (q.get('utm_source') || '').replace(/[^A-Za-z0-9_-]/g, '');
  if (utm) mark(utm);
  if (!r) return;
  fetch(API + '/post/ref?code=' + encodeURIComponent(r)).then(function (x) { return x.json(); }).then(function (j) {
    if (!j.ok || !j.all) return;
    cur = r; mark(r);
    document.querySelectorAll('[data-ref-who]').forEach(function (el) { el.textContent = j.name + ' さんからのご紹介です'; el.hidden = false; });
    document.querySelectorAll('[data-ref-row]').forEach(function (el) { el.hidden = true; });
  }).catch(function () {});
})();

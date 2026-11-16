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

/* ============================================================
   7問でわかる、減らす・整える・渡す
   - 外部ライブラリなし / 通信なし
   - 入力内容は localStorage（このブラウザ）にのみ保存
   - すべて選択式。振り分けはツールが行い、本人は判断しない
   ============================================================ */

(function () {
  'use strict';

  var STORE_KEY = 'jigyo-sekkeizu.v2';
  var TOTAL = 7;

  var $  = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- 業務リスト（Q3〜Q6 の選択肢） ---------- */

  var TASKS = [
    { key: 'inq',    label: '問い合わせの返事' },
    { key: 'book',   label: '予約・日程調整' },
    { key: 'sns',    label: 'SNS投稿' },
    { key: 'docs',   label: '見積・請求・納品書' },
    { key: 'free',   label: '無料相談・体験' },
    { key: 'menu',   label: '売れていないメニューの維持' },
    { key: 'excel',  label: '複数のエクセル・管理表' },
    { key: 'disc',   label: '値引き・キャンセル対応' },
    { key: 'remind', label: 'リマインド・お礼連絡' },
    { key: 'mat',    label: '講座・資料づくり' },
    { key: 'acct',   label: '経理・入力' },
    { key: 'stock',  label: '仕入れ・在庫' },
    { key: 'other',  label: 'その他' }
  ];

  // 本人の答えに関係なく「減らす候補」に入れる定番（重なっている・効いていないことが多いもの）
  var AUTO_REDUCE = ['excel', 'menu', 'free', 'sns'];

  // 結果に添える一言（商品カードの例と同じ言い方に揃える）
  var HINT = {
    reduce:  { excel: '→ 1つに', docs: '→ 1枚に', menu: '→ やめる', free: '→ やめる、か有料に', sns: '→ 週1に', stock: '→ 品目を絞る', mat: '→ 使い回す', _: '→ やめる・まとめる' },
    arrange: { inq: '→ 定型文に', book: '→ 手順書に', disc: '→ 1枚の決まりに', docs: '→ ひな形に', mat: '→ 型に', acct: '→ 月1回の手順に', remind: '→ 定型文に', free: '→ 流れを1枚に', _: '→ 手順書に' },
    hand:    { inq: '→ AIに', remind: '→ AIに', sns: '→ AIに', book: '→ 予約の仕組みか、人に', acct: '→ 人に', stock: '→ 人に', _: '→ 引き継ぎ表に' }
  };

  var Q1_TEXT = {
    same: '3年後も、今と同じ量で続けたい。',
    less: '3年後は、週3日くらいに減らしたい。',
    behind: '3年後は、自分は前に出ず、回る形にしたい。',
    undecided: '3年後の働き方は、まだ決めていない。'
  };

  /* ---------- 状態 ---------- */

  var current = 1;
  var A = { q1: '', q2: '', q3: [], q3other: '', q4: [], q5: [], q6: [], q7: '' };

  /* ============================================================
     保存 / 復元
     ============================================================ */

  function save() {
    try { localStorage.setItem(STORE_KEY, JSON.stringify({ current: current, a: A })); } catch (e) {}
  }

  function restore() {
    try {
      var raw = localStorage.getItem(STORE_KEY);
      if (!raw) return;
      var d = JSON.parse(raw);
      if (d && d.a) {
        A.q1 = d.a.q1 || ''; A.q2 = d.a.q2 || ''; A.q3 = d.a.q3 || []; A.q3other = d.a.q3other || '';
        A.q4 = d.a.q4 || []; A.q5 = d.a.q5 || []; A.q6 = d.a.q6 || []; A.q7 = d.a.q7 || '';
      }
      if (d && d.current >= 1 && d.current <= TOTAL) current = d.current;
    } catch (e) {}
  }

  /* ============================================================
     ユーティリティ
     ============================================================ */

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function labelOf(key) {
    if (key === 'other') return A.q3other ? A.q3other : 'その他';
    var t = TASKS.filter(function (x) { return x.key === key; })[0];
    return t ? t.label : key;
  }

  function has(arr, key) { return arr.indexOf(key) >= 0; }

  function toggle(arr, key, on) {
    var i = arr.indexOf(key);
    if (on && i < 0) arr.push(key);
    if (!on && i >= 0) arr.splice(i, 1);
  }

  /* ============================================================
     選択リストの描画
     ============================================================ */

  // 複数選択（チェックボックス）
  function renderPick(containerId, keys, selected, name) {
    var box = $('#' + containerId);
    box.innerHTML = keys.map(function (k) {
      var on = has(selected, k);
      return '<label class="wish pick' + (on ? ' is-on' : '') + '" data-key="' + k + '">' +
        '<span class="wish-head">' +
          '<input type="checkbox" name="' + name + '" value="' + k + '"' + (on ? ' checked' : '') + '>' +
          '<span class="box" aria-hidden="true"></span>' +
          '<span class="wish-label">' + esc(labelOf(k)) + '</span>' +
        '</span></label>';
    }).join('');
    $$('input', box).forEach(function (cb) {
      cb.addEventListener('change', function () {
        toggle(selected, cb.value, cb.checked);
        cb.closest('.wish').classList.toggle('is-on', cb.checked);
        if (containerId === 'q3List') syncOther();
        save();
      });
    });
  }

  function syncOther() {
    var on = has(A.q3, 'other');
    $('#q3OtherField').hidden = !on;
  }

  function renderQ3() {
    var none = A.q2 === 'none';
    $('#q3Title').textContent = none ? '今、やっている業務はどれですか？' : '具体的に、どれですか？';
    $('#q3Lead').textContent = none ? '負担かどうかは気にせず、やっているものをすべて選んでください。' : 'あてはまるものを、すべて選んでください。';
    renderPick('q3List', TASKS.map(function (t) { return t.key; }), A.q3, 'q3');
    syncOther();
  }

  function renderSub(n) {
    var keys = TASKS.map(function (t) { return t.key; }).filter(function (k) { return has(A.q3, k); });
    var sel = A['q' + n];
    // Q3 から外れたものは選択からも外す
    for (var i = sel.length - 1; i >= 0; i--) if (!has(keys, sel[i])) sel.splice(i, 1);
    renderPick('q' + n + 'List', keys, sel, 'q' + n);
    $('#q' + n + 'Empty').hidden = keys.length > 0;
  }

  function renderQ6() {
    renderPick('q6List', TASKS.map(function (t) { return t.key; }).filter(function (k) { return k !== 'other' || has(A.q3, 'other'); }), A.q6, 'q6');
  }

  /* ============================================================
     振り分け（ツールが判断する）
     ============================================================ */

  function classify() {
    var arrange = A.q4.slice();
    var hand = A.q5.slice();
    // Q6（止まる）で、Q5に無いものも渡す候補に足す。両方に入ったものを先頭に
    A.q6.forEach(function (k) { if (!has(hand, k)) hand.push(k); });
    hand.sort(function (a, b) {
      var sa = (has(A.q5, a) ? 1 : 0) + (has(A.q6, a) ? 1 : 0);
      var sb = (has(A.q5, b) ? 1 : 0) + (has(A.q6, b) ? 1 : 0);
      return sb - sa;
    });
    var reduce = [];
    A.q3.forEach(function (k) {
      var auto = has(AUTO_REDUCE, k);
      var elsewhere = has(arrange, k) || has(A.q5, k);
      if (auto || !elsewhere) reduce.push(k);
    });
    // 定番を先頭に
    reduce.sort(function (a, b) { return (has(AUTO_REDUCE, b) ? 1 : 0) - (has(AUTO_REDUCE, a) ? 1 : 0); });

    var n = A.q6.length;
    var level = n <= 1 ? 'low' : (n <= 3 ? 'mid' : 'high');
    return { reduce: reduce, arrange: arrange, hand: hand, level: level, stopCount: n };
  }

  function hint(cat, key) { return HINT[cat][key] || HINT[cat]._; }

  function candidateOptions() {
    var c = classify();
    var opts = [];
    c.reduce.forEach(function (k) { opts.push({ v: 'reduce:' + k, cat: '減らす', label: labelOf(k), h: hint('reduce', k) }); });
    c.arrange.forEach(function (k) { opts.push({ v: 'arrange:' + k, cat: '整える', label: labelOf(k), h: hint('arrange', k) }); });
    c.hand.forEach(function (k) { opts.push({ v: 'hand:' + k, cat: '渡す', label: labelOf(k), h: hint('hand', k) }); });
    return opts;
  }

  function renderQ7() {
    var opts = candidateOptions();
    var box = $('#q7List');
    if (!opts.length) {
      box.innerHTML = '<p class="hint">候補がまだありません。Q3で業務を選ぶと、ここに並びます。</p>';
      return;
    }
    if (A.q7 && !opts.some(function (o) { return o.v === A.q7; }) && A.q7 !== 'later') A.q7 = '';
    var html = opts.map(function (o) {
      var on = A.q7 === o.v;
      return '<label class="choice' + (on ? ' is-on' : '') + '">' +
        '<input type="radio" name="q7" value="' + esc(o.v) + '"' + (on ? ' checked' : '') + '>' +
        '<span class="choice-body"><span class="choice-cat">' + o.cat + '</span><span class="choice-title">' + esc(o.label) + ' <span class="choice-hint">' + esc(o.h) + '</span></span></span>' +
        '</label>';
    });
    html.push('<label class="choice' + (A.q7 === 'later' ? ' is-on' : '') + '">' +
      '<input type="radio" name="q7" value="later"' + (A.q7 === 'later' ? ' checked' : '') + '>' +
      '<span class="choice-body"><span class="choice-title">まだ決めない（個別相談で決める）</span></span></label>');
    box.innerHTML = html.join('');
    $$('input', box).forEach(function (r) {
      r.addEventListener('change', function () {
        A.q7 = r.value;
        $$('.choice', box).forEach(function (c) { c.classList.toggle('is-on', $('input', c).checked); });
        save();
      });
    });
  }

  /* ============================================================
     ステップ進行
     ============================================================ */

  function prepare(n) {
    if (n === 3) renderQ3();
    if (n === 4) renderSub(4);
    if (n === 5) renderSub(5);
    if (n === 6) renderQ6();
    if (n === 7) renderQ7();
  }

  function goto(n) {
    if (n < 1) n = 1;
    if (n > TOTAL) n = TOTAL;
    current = n;
    prepare(n);
    $$('.step').forEach(function (s) { s.classList.toggle('is-active', Number(s.dataset.step) === n); });
    var active = $('.step[data-step="' + n + '"]');
    $('#stepNow').textContent = n;
    $('#barFill').style.width = (n / TOTAL * 100) + '%';
    $('#progressTitle').textContent = active ? active.dataset.title : '';
    $('#prevBtn').hidden = (n === 1);
    $('#nextBtn').textContent = (n === TOTAL) ? '結果を見る' : '次へ';
    save();
    window.scrollTo({ top: 0, behavior: 'auto' });
  }

  function syncRadios() {
    ['q1', 'q2'].forEach(function (q) {
      $$('input[name="' + q + '"]').forEach(function (r) {
        r.checked = (A[q] === r.value);
        r.closest('.choice').classList.toggle('is-on', r.checked);
      });
    });
  }

  /* ============================================================
     結果
     ============================================================ */

  function list(cat, keys, emptyText) {
    if (!keys.length) return '<p class="empty">' + esc(emptyText) + '</p>';
    return '<ul class="cand-list">' + keys.map(function (k) {
      return '<li><span class="cand-name">' + esc(labelOf(k)) + '</span><span class="cand-hint">' + esc(hint(cat, k)) + '</span></li>';
    }).join('') + '</ul>';
  }

  function buildResult() {
    var c = classify();

    $('#resultLede').textContent = (Q1_TEXT[A.q1] ? Q1_TEXT[A.q1] + ' ' : '') + '診断ではありません。いま選んだものを、3つの箱に分けて並べただけです。';

    $('#r1').innerHTML = list('reduce', c.reduce, '負担に思う業務は、すべて「整える」か「渡す」に振り分けられました。減らす候補は、いまのところありません。');
    $('#r2').innerHTML = list('arrange', c.arrange, 'Q4で選んだものがありません。「毎回ゼロから考えているもの」が思い当たったら、戻って選んでみてください。');
    $('#r3').innerHTML = list('hand', c.hand, 'Q5・Q6で選んだものがありません。「自分が休んだら止まるもの」が思い当たったら、戻って選んでみてください。');

    $$('.dep-step').forEach(function (s) { s.classList.toggle('is-on', s.dataset.level === c.level); });
    var depText = {
      low: '1か月休んでも止まるものは' + c.stopCount + '件。いまは、あなたが止まっても事業はあまり止まりません。',
      mid: '1か月休むと止まるものが' + c.stopCount + '件。いくつかは、あなたの頭の中にしかない手順で回っています。',
      high: '1か月休むと止まるものが' + c.stopCount + '件。事業が、あなた自身の稼働にかなり依存しています。'
    };
    $('#depNote').textContent = depText[c.level] + ' 高いことが悪いという意味ではありません。どこから渡せるかを見るための目安です。';

    var r4 = '';
    if (A.q7 === 'later') {
      r4 = '<p class="lead-line">まだ決めない。個別相談で、一緒に決める。</p>';
    } else if (A.q7) {
      var parts = A.q7.split(':');
      var catName = { reduce: '減らす', arrange: '整える', hand: '渡す' }[parts[0]];
      r4 = '<p class="lead-line">' + esc(catName) + '：' + esc(labelOf(parts[1])) + ' ' + esc(hint(parts[0], parts[1])) + '</p>' +
           '<p>全部ではなく、これひとつ。90日後に「これは終わった」と言える状態を目指します。</p>';
    } else {
      r4 = '<p class="empty">まだ選んでいません。Q7に戻って、ひとつ選んでください。</p>';
    }
    $('#r4').innerHTML = r4;
  }

  function showResult() {
    buildResult();
    $('#app').hidden = true;
    $('#result').hidden = false;
    window.scrollTo({ top: 0, behavior: 'auto' });
  }

  function showForm() {
    $('#result').hidden = true;
    $('#app').hidden = false;
    window.scrollTo({ top: 0, behavior: 'auto' });
  }

  /* ============================================================
     初期化
     ============================================================ */

  function init() {
    ['q1', 'q2'].forEach(function (q) {
      $$('input[name="' + q + '"]').forEach(function (r) {
        r.addEventListener('change', function () { A[q] = r.value; syncRadios(); save(); });
      });
    });

    $('#q3_other').addEventListener('input', function () { A.q3other = this.value; save(); });

    $('#nextBtn').addEventListener('click', function () {
      if (current === TOTAL) showResult();
      else goto(current + 1);
    });
    $('#prevBtn').addEventListener('click', function () { goto(current - 1); });

    $('#printBtn').addEventListener('click', function () { window.print(); });
    $('#backBtn').addEventListener('click', showForm);

    $('#resetBtn').addEventListener('click', function () {
      if (!window.confirm('入力した内容をすべて消して、はじめからやり直します。よろしいですか？')) return;
      try { localStorage.removeItem(STORE_KEY); } catch (e) {}
      location.reload();
    });

    restore();
    $('#q3_other').value = A.q3other;
    syncRadios();
    goto(current);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();

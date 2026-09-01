/* ============================================================
   15分でつくる、これからの事業設計図
   - 外部ライブラリなし / 通信なし
   - 入力内容は localStorage（このブラウザ）にのみ保存
   ============================================================ */

(function () {
  'use strict';

  var STORE_KEY = 'jigyo-sekkeizu.v1';
  var TOTAL = 7;

  var $  = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- Q5 の選択肢 ---------- */

  var WISHES = [
    { key: 'more',   label: '増やしたい',   ph: '例：既存のお客さまとの相談の時間' },
    { key: 'less',   label: '減らしたい',   ph: '例：見積・請求まわりの作業' },
    { key: 'assign', label: '人に任せたい', ph: '例：一次対応、日程調整' },
    { key: 'system', label: '仕組みにしたい', ph: '例：問い合わせから見積までの流れ' },
    { key: 'ai',     label: 'AIに任せたい', ph: '例：議事録の整理、下書きづくり' },
    { key: 'stop',   label: 'やめたい',     ph: '例：採算が合わなくなった仕事' }
  ];

  /* ---------- 状態 ---------- */

  var current = 1;
  var tasks = [];      // { name: '...', kind: 'only'|'know'|'' }
  var taskSeq = 0;

  /* ============================================================
     数値まわり
     ============================================================ */

  function digits(str) {
    return String(str == null ? '' : str)
      .replace(/[０-９]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0xFEE0); })
      .replace(/[^0-9]/g, '');
  }

  function decimalDigits(str) {
    var s = String(str == null ? '' : str)
      .replace(/[０-９．]/g, function (c) {
        return c === '．' ? '.' : String.fromCharCode(c.charCodeAt(0) - 0xFEE0);
      })
      .replace(/[^0-9.]/g, '');
    var parts = s.split('.');
    return parts.length > 1 ? parts[0] + '.' + parts.slice(1).join('') : s;
  }

  function comma(n) {
    return Number(n).toLocaleString('ja-JP');
  }

  // 12000000 -> 「1,200万円」
  function jpYen(n) {
    if (n == null || !isFinite(n)) return '—';
    var neg = n < 0;
    var v = Math.abs(Math.round(n));
    if (v === 0) return '0円';
    var oku  = Math.floor(v / 100000000);
    var man  = Math.floor((v % 100000000) / 10000);
    var rest = v % 10000;
    var s = '';
    if (oku)  s += comma(oku) + '億';
    if (man)  s += comma(man) + '万';
    if (rest || !s) s += comma(rest);
    return (neg ? '−' : '') + s + '円';
  }

  function numOf(el) {
    if (!el) return null;
    var raw = el.classList.contains('money') ? digits(el.value) : decimalDigits(el.value);
    if (raw === '' || raw === '.') return null;
    var n = Number(raw);
    return isFinite(n) ? n : null;
  }

  /* 金額欄：入力しながら桁区切り。カーソルは末尾寄りを維持する。 */
  function bindMoney(el) {
    var reading = $('.reading[data-reading-for="' + el.id + '"]');

    function render() {
      var raw = digits(el.value);
      var tailFromEnd = el.value.length - (el.selectionStart == null ? el.value.length : el.selectionStart);
      el.value = raw === '' ? '' : comma(Number(raw));
      if (document.activeElement === el) {
        var pos = Math.max(0, el.value.length - tailFromEnd);
        try { el.setSelectionRange(pos, pos); } catch (e) {}
      }
      if (reading) reading.textContent = raw === '' ? '' : jpYen(Number(raw));
    }

    el.addEventListener('input', function () { render(); updateCalc(); save(); });
    el.addEventListener('blur',  function () { render(); });
    el._render = render;
  }

  function bindNum(el) {
    el.addEventListener('input', function () {
      var d = decimalDigits(el.value);
      if (d !== el.value) el.value = d;
      updateCalc();
      save();
    });
  }

  /* ============================================================
     自動計算（Q2 / Q3）
     ============================================================ */

  function figures() {
    var income  = numOf($('#q2_income'));
    var cost    = numOf($('#q2_cost'));
    var invest  = numOf($('#q2_invest'));
    var sales   = numOf($('#q3_sales'));
    var expense = numOf($('#q3_expense'));

    var hasNeed = (income != null || cost != null || invest != null);
    var need = hasNeed ? (income || 0) + (cost || 0) + (invest || 0) : null;

    var hasBal = (sales != null || expense != null);
    var balance = hasBal ? (sales || 0) - (expense || 0) : null;

    return {
      income: income, cost: cost, invest: invest,
      sales: sales, expense: expense,
      need: need,
      balance: balance,
      diff: (need != null && balance != null) ? balance - need : null,
      hoursNow: numOf($('#q3_hours')),
      wantDays: numOf($('#q1_days')),
      wantHours: numOf($('#q1_hours'))
    };
  }

  function updateCalc() {
    var f = figures();

    $('#needValue').textContent = f.need == null ? '—' : jpYen(f.need);

    var bv = $('#balanceValue');
    bv.textContent = f.balance == null ? '—' : jpYen(f.balance);
    bv.classList.toggle('minus', f.balance != null && f.balance < 0);

    var dv = $('#diffValue');
    if (f.diff == null) {
      dv.textContent = '—';
      dv.classList.remove('minus');
    } else if (f.diff >= 0) {
      dv.textContent = '＋' + jpYen(f.diff);
      dv.classList.remove('minus');
    } else {
      dv.textContent = '−' + jpYen(Math.abs(f.diff));
      dv.classList.add('minus');
    }
  }

  /* ============================================================
     Q5：変えたいこと
     ============================================================ */

  function buildWishes() {
    var box = $('#wishlist');
    box.innerHTML = '';

    WISHES.forEach(function (w) {
      var el = document.createElement('div');
      el.className = 'wish';
      el.dataset.key = w.key;
      el.innerHTML =
        '<label class="wish-head">' +
          '<input type="checkbox" id="wish_' + w.key + '">' +
          '<span class="box" aria-hidden="true"></span>' +
          '<span class="wish-label">' + w.label + '</span>' +
        '</label>' +
        '<div class="wish-note">' +
          '<textarea id="wishnote_' + w.key + '" rows="2" placeholder="' + w.ph + '"></textarea>' +
        '</div>';

      var cb = $('input', el);
      cb.addEventListener('change', function () {
        el.classList.toggle('is-on', cb.checked);
        if (cb.checked) $('textarea', el).focus();
        save();
      });
      $('textarea', el).addEventListener('input', save);

      box.appendChild(el);
    });
  }

  function wishState() {
    return $$('.wish').map(function (el) {
      return {
        key: el.dataset.key,
        label: WISHES.filter(function (w) { return w.key === el.dataset.key; })[0].label,
        on: $('input', el).checked,
        note: $('textarea', el).value.trim()
      };
    });
  }

  /* ============================================================
     Q6：止まりそうな仕事と、その分け方
     ============================================================ */

  function renderTasks() {
    var box = $('#tasklist');
    box.innerHTML = '';

    tasks.forEach(function (t, i) {
      var el = document.createElement('div');
      el.className = 'task';
      el.innerHTML =
        '<div class="task-top">' +
          '<p class="task-name"></p>' +
          '<button type="button" class="task-del" aria-label="削除">×</button>' +
        '</div>' +
        '<div class="seg">' +
          '<button type="button" data-kind="only">自分にしかできない仕事</button>' +
          '<button type="button" data-kind="know">自分しかやり方を知らない仕事</button>' +
        '</div>';

      $('.task-name', el).textContent = t.name;

      $$('.seg button', el).forEach(function (b) {
        if (b.dataset.kind === t.kind) b.classList.add('is-on');
        b.addEventListener('click', function () {
          tasks[i].kind = (tasks[i].kind === b.dataset.kind) ? '' : b.dataset.kind;
          renderTasks();
          save();
        });
      });

      $('.task-del', el).addEventListener('click', function () {
        tasks.splice(i, 1);
        renderTasks();
        save();
      });

      box.appendChild(el);
    });

    $('#tasklistGuide').style.display = tasks.length ? '' : 'none';
  }

  function addTask() {
    var input = $('#q6_input');
    var name = input.value.trim();
    if (!name) { input.focus(); return; }
    tasks.push({ name: name, kind: '' });
    input.value = '';
    renderTasks();
    save();
    input.focus();
  }

  /* ============================================================
     ステップ移動
     ============================================================ */

  function goto(n) {
    current = Math.min(TOTAL, Math.max(1, n));

    $$('.step').forEach(function (s) {
      s.classList.toggle('is-active', Number(s.dataset.step) === current);
    });

    $('#stepNow').textContent = current;
    $('#barFill').style.width = (current / TOTAL * 100) + '%';
    $('#progressTitle').textContent = $('.step[data-step="' + current + '"]').dataset.title;

    $('#prevBtn').hidden = (current === 1);
    $('#nextBtn').textContent = (current === TOTAL) ? '結果をみる' : '次へ';

    window.scrollTo({ top: 0, behavior: 'auto' });
    save();
  }

  /* ============================================================
     保存・復元
     ============================================================ */

  var FIELDS = [
    'q1_days', 'q1_hours', 'q1_want', 'q1_less',
    'q2_income', 'q2_cost', 'q2_invest',
    'q3_sales', 'q3_expense', 'q3_hours',
    'q6_memo', 'q7_one'
  ];

  var saveTimer = null;

  function save() {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(function () {
      var data = { step: current, tasks: tasks, wishes: {}, fields: {} };
      FIELDS.forEach(function (id) {
        var el = document.getElementById(id);
        if (el) data.fields[id] = el.value;
      });
      var q4 = $('input[name="q4"]:checked');
      data.q4 = q4 ? q4.value : '';
      wishState().forEach(function (w) { data.wishes[w.key] = { on: w.on, note: w.note }; });
      try { localStorage.setItem(STORE_KEY, JSON.stringify(data)); } catch (e) {}
    }, 200);
  }

  function restore() {
    var data;
    try { data = JSON.parse(localStorage.getItem(STORE_KEY) || 'null'); } catch (e) { data = null; }
    if (!data) return;

    FIELDS.forEach(function (id) {
      var el = document.getElementById(id);
      if (el && data.fields && typeof data.fields[id] === 'string') el.value = data.fields[id];
    });

    $$('.money').forEach(function (el) { if (el._render) el._render(); });

    if (data.q4) {
      var r = $('input[name="q4"][value="' + data.q4 + '"]');
      if (r) { r.checked = true; syncChoices(); }
    }

    if (data.wishes) {
      $$('.wish').forEach(function (el) {
        var w = data.wishes[el.dataset.key];
        if (!w) return;
        $('input', el).checked = !!w.on;
        el.classList.toggle('is-on', !!w.on);
        $('textarea', el).value = w.note || '';
      });
    }

    if (Array.isArray(data.tasks)) {
      tasks = data.tasks.filter(function (t) { return t && typeof t.name === 'string'; });
    }

    if (data.step) current = data.step;
  }

  function syncChoices() {
    $$('.choice').forEach(function (c) {
      c.classList.toggle('is-on', $('input', c).checked);
    });
  }

  /* ============================================================
     結果
     ============================================================ */

  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  function p(text, cls) {
    return '<p' + (cls ? ' class="' + cls + '"' : '') + '>' + esc(text) + '</p>';
  }

  function round1(n) {
    return Math.round(n * 10) / 10;
  }

  function firstLine(s) {
    var t = String(s || '').trim().split(/\r?\n/)[0].trim();
    return t.length > 34 ? t.slice(0, 34) + '…' : t;
  }

  function dependency(f) {
    var score = 0;

    if (f.hoursNow != null) {
      if (f.hoursNow >= 55) score += 3;
      else if (f.hoursNow >= 45) score += 2;
      else if (f.hoursNow >= 35) score += 1;
    }

    var only = tasks.filter(function (t) { return t.kind === 'only'; }).length;
    var know = tasks.filter(function (t) { return t.kind === 'know'; }).length;

    if (tasks.length >= 5) score += 2;
    else if (tasks.length >= 3) score += 1;

    score += Math.min(2, only);
    if (know >= 2) score += 1;

    var q4 = ($('input[name="q4"]:checked') || {}).value || '';
    if (q4 === 'hard') score += 1;

    var w = wishState();
    var wantsHandOver = w.some(function (x) {
      return x.on && (x.key === 'assign' || x.key === 'system' || x.key === 'ai');
    });
    if (wantsHandOver) score += 1;

    // 手がかりが何も無いときは、段階を言い切らない
    var thin = (f.hoursNow == null && tasks.length === 0);
    var level = thin ? 'none' : (score >= 6 ? 'high' : (score >= 3 ? 'mid' : 'low'));
    return { level: level, score: score, only: only, know: know };
  }

  function buildResult() {
    var f = figures();
    var dep = dependency(f);
    var w = wishState();
    var on = function (k) { return w.some(function (x) { return x.on && x.key === k; }); };
    var noteOf = function (k) {
      var it = w.filter(function (x) { return x.key === k; })[0];
      return it && it.on ? it.note : '';
    };
    var q4 = ($('input[name="q4"]:checked') || {}).value || '';
    var wantWeek = (f.wantDays != null && f.wantHours != null) ? f.wantDays * f.wantHours : null;

    /* ---- 01 今の事業の状態 ---- */
    var c1 = '';
    if (f.hoursNow != null && f.balance != null) {
      c1 += p('いまの事業は、週およそ' + round1(f.hoursNow) + '時間の稼働で動いていて、年間の簡易収支は' + jpYen(f.balance) + 'です。', 'lead-line');
    } else if (f.hoursNow != null) {
      c1 += p('いまの事業は、週およそ' + round1(f.hoursNow) + '時間の稼働で動いています。', 'lead-line');
    } else if (f.balance != null) {
      c1 += p('いまの事業の年間の簡易収支は、' + jpYen(f.balance) + 'です。', 'lead-line');
    } else {
      c1 += p('今回は数字を入れずに進めていただきました。ここから先は、書いていただいた言葉のほうを手がかりにします。', 'lead-line');
    }

    if (f.diff != null && f.diff >= 0) {
      c1 += p('Q2で挙げた金額は、いまの収支でひとまず支えられている状態です。ここから先は、同じ金額をどんな時間の使い方でつくるか、という話になっていきます。');
    } else if (f.diff != null) {
      c1 += p('Q2で挙げた金額には、いまのところ届いていません。ただ、これは売上を増やす以外にも道のある差です。費用の置き場所や、仕事の組み合わせを見直すことでも動きます。');
    }

    if (f.hoursNow != null && f.hoursNow >= 50) {
      c1 += p('稼働時間から見ると、いまは手を動かす時間が一日の大半を占めているように見えます。考える時間そのものが、いまは取りにくい状態かもしれません。');
    }

    if (tasks.length) {
      c1 += p('1か月休んだときに止まりそうな仕事として、' + tasks.length + '件を書き出していただきました。この数がそのまま、事業がいまどこに寄りかかっているかを表しています。');
    }

    var figs = '';
    if (f.need != null)    figs += '<div class="fig-row"><span>最低限必要な年間金額</span><span>' + jpYen(f.need) + '</span></div>';
    if (f.balance != null) figs += '<div class="fig-row"><span>年間の簡易収支</span><span>' + jpYen(f.balance) + '</span></div>';
    if (f.diff != null)    figs += '<div class="fig-row"><span>その差</span><span>' + (f.diff >= 0 ? '＋' : '−') + jpYen(Math.abs(f.diff)) + '</span></div>';
    if (f.hoursNow != null) figs += '<div class="fig-row"><span>いまの週あたり労働時間</span><span>' + round1(f.hoursNow) + '時間</span></div>';
    if (figs) c1 += '<div class="figs">' + figs + '</div>';

    $('#r1').innerHTML = c1;

    /* ---- 02 理想とのギャップ ---- */
    var c2 = '';
    if (wantWeek != null) {
      c2 += p('3年後に望む働き方は、週' + round1(f.wantDays) + '日・1日' + round1(f.wantHours) + '時間。週にするとおよそ' + round1(wantWeek) + '時間です。', 'lead-line');
      if (f.hoursNow != null) {
        var gapH = f.hoursNow - wantWeek;
        if (gapH > 0.5) {
          c2 += p('いまは週' + round1(f.hoursNow) + '時間なので、週あたりおよそ' + round1(gapH) + '時間ぶんの開きがあります。3年かけて埋めるとすれば、1年あたり週' + round1(gapH / 3) + '時間ぶんという見方もできます。');
        } else if (gapH < -0.5) {
          c2 += p('いまは週' + round1(f.hoursNow) + '時間なので、時間の面ではすでに希望の範囲に入っています。ここで見るとすれば、時間の長さより、その時間を何に使っているかのほうかもしれません。');
        } else {
          c2 += p('いまの週' + round1(f.hoursNow) + '時間とほぼ同じ長さです。変えたいのは時間の量ではなく、中身のほうだと考えられます。');
        }
      }
    } else {
      c2 += p('望む働き方の日数と時間は、今回は数字にしていただいていません。もし手が空いたときに、そこだけ埋め直してみてください。', 'lead-line');
    }

    if (f.need != null && f.balance != null) {
      if (f.diff >= 0) {
        c2 += p('金額の面では、' + jpYen(f.need) + 'に対していまの簡易収支が' + jpYen(f.balance) + '。差は埋まっています。');
      } else {
        c2 += p('金額の面では、' + jpYen(f.need) + 'に対していまの簡易収支が' + jpYen(f.balance) + '。' + jpYen(Math.abs(f.diff)) + 'の開きがあります。');
      }
    }

    if (q4 === 'near')    c2 += p('このまま3年続けても近づける、という見立てでした。だとすれば、いま優先すべきは大きな方向転換ではなく、続けられる形を保つことのほうかもしれません。');
    if (q4 === 'unknown') c2 += p('近づけるかどうかは、まだわからないという状態でした。わからないことは、判断を先送りしているのではなく、判断するための材料がまだ揃っていないだけ、ということもあります。');
    if (q4 === 'hard')    c2 += p('このままでは難しい、という見立てでした。それが言葉にできている時点で、次に触るところは、もう半分見えているとも言えます。');

    var lessTxt = $('#q1_less').value.trim();
    if (lessTxt) c2 += p('「減らしたい・やめたい」と書かれた仕事は、この開きを考えるときの入口になります。');

    $('#r2').innerHTML = c2;

    /* ---- 03 自分依存度 ---- */
    $$('.dep-step').forEach(function (el) {
      el.classList.toggle('is-on', el.dataset.level === dep.level);
    });

    var c3 = '';
    if (dep.level === 'none') {
      c3 += p('今回の入力からは、どのくらい自分に寄りかかっているかまでは読み取れませんでした。', 'lead-line');
      c3 += p('週の労働時間と、1か月休んだときに止まりそうな仕事。この2つを書き足すと、ここは輪郭を持ちはじめます。');
    } else if (dep.level === 'high') {
      c3 += p('いまは、あなた自身の稼働に事業が強めに寄りかかっている状態のようです。', 'lead-line');
    } else if (dep.level === 'mid') {
      c3 += p('いまは、あなた自身の稼働に事業が比較的強く依存しています。同時に、手放せそうな部分もいくつか見えています。', 'lead-line');
    } else {
      c3 += p('いまのところ、事業はあなた一人の稼働だけに寄りかかってはいないようです。', 'lead-line');
    }

    if (dep.only || dep.know) {
      var parts = [];
      if (dep.only) parts.push('「自分にしかできない仕事」が' + dep.only + '件');
      if (dep.know) parts.push('「自分しかやり方を知らない仕事」が' + dep.know + '件');
      c3 += p('書き出していただいたなかで、' + parts.join('、') + 'ありました。');
    }

    if (dep.know) {
      c3 += p('「自分しかやり方を知らない仕事」は、多くの場合、手順を外に出せば人にも仕組みにも渡せる種類のものです。まず触るとしたら、こちらのほうが動かしやすい場所です。');
    }
    if (dep.only) {
      c3 += p('一方で「自分にしかできない仕事」は、無理に渡すものではありません。むしろ、そこに時間を残すために他をどうするか、という順番で考える対象です。');
    }
    if (!tasks.length && dep.level !== 'none') {
      c3 += p('Q6の書き出しは今回そのままにされていました。時間のあるときに3つほど書き足すと、この指標はもう少し輪郭を持ちます。');
    }

    $('#r3').innerHTML = c3;

    /* ---- 04 次の90日の一手 ---- */
    var acts = [];
    var q7 = $('#q7_one').value.trim();

    if (q7) acts.push('ご自身で挙げた「' + firstLine(q7) + '」を、90日の起点に置く。まず、最初の一週間で何をするかだけ決める。');

    var knowTask = tasks.filter(function (t) { return t.kind === 'know'; })[0];
    if (knowTask) {
      acts.push('「' + firstLine(knowTask.name) + '」の手順を、一度だけ書き出してみる。渡すかどうかは、書いたあとに決めれば足ります。');
    } else if (tasks.length) {
      acts.push('書き出した仕事のうち1つを選び、「自分にしかできない」のか「自分しかやり方を知らない」のか、あらためて分けてみる。');
    } else {
      acts.push('毎週かならず繰り返している仕事を、3つ書き出してみる。');
    }

    if (on('ai')) {
      acts.push('AIで整理できそうな業務を1つだけ選び、90日のうちに一度試してみる。' + (noteOf('ai') ? '（書かれていた「' + firstLine(noteOf('ai')) + '」あたりから）' : ''));
    }
    if (on('stop') || on('less')) {
      var src = noteOf('stop') || noteOf('less');
      acts.push('減らしたい・やめたい仕事を1つ選び、止めた場合に実際どこが困るかを書き出してみる。' + (src ? '（例：' + firstLine(src) + '）' : ''));
    }
    if (on('assign') || on('system')) {
      acts.push('人に任せたい・仕組みにしたいことのうち、判断の基準になっている考え方を、ひとつだけ言葉にしてみる。');
    }
    if (dep.level === 'high' && acts.length < 3) {
      acts.push('1週間、自分が何にどれだけ時間を使ったかを記録してみる。数えるだけで、次に触る場所が決まることがあります。');
    }
    if (f.diff != null && f.diff < 0 && acts.length < 3) {
      acts.push('いまの売上が、どの仕事からどれくらい来ているかを、上位3つに分けて眺めてみる。');
    }
    if (!acts.length) {
      acts.push('毎週かならず繰り返している仕事を、3つ書き出してみる。');
    }

    acts = acts.slice(0, 3);

    $('#r4').innerHTML =
      '<ul class="actions-list">' +
        acts.map(function (a) { return '<li>' + esc(a) + '</li>'; }).join('') +
      '</ul>' +
      p('どれも、90日のあいだに一度やれば足りるくらいの大きさにしています。', 'card-note');

    /* ---- 書き出した言葉 ---- */
    var recap = [];
    function block(label, text) {
      if (!String(text || '').trim()) return;
      recap.push('<div class="recap-block"><p class="recap-label">' + esc(label) + '</p><p class="recap-text">' + esc(String(text).trim()) + '</p></div>');
    }

    block('やりたい仕事', $('#q1_want').value);
    block('減らしたい・やめたい仕事', $('#q1_less').value);

    var wishLines = w.filter(function (x) { return x.on; })
      .map(function (x) { return '・' + x.label + (x.note ? '：' + x.note : ''); }).join('\n');
    block('変えたいこと', wishLines);

    if (tasks.length) {
      var kindName = { only: '自分にしかできない', know: '自分しかやり方を知らない', '': '未分類' };
      block('休んだら止まりそうな仕事',
        tasks.map(function (t) { return '・' + t.name + '（' + kindName[t.kind || ''] + '）'; }).join('\n'));
    }

    block('書きながら気づいたこと', $('#q6_memo').value);
    block('90日でひとつだけ変えるなら', q7);

    $('#recap').innerHTML = recap.join('');
    $('#recapCard').hidden = (recap.length === 0);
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
    buildWishes();

    $$('.money').forEach(bindMoney);
    $$('.num').forEach(bindNum);

    FIELDS.forEach(function (id) {
      var el = document.getElementById(id);
      if (el && !el.classList.contains('money') && !el.classList.contains('num')) {
        el.addEventListener('input', save);
      }
    });

    $$('input[name="q4"]').forEach(function (r) {
      r.addEventListener('change', function () { syncChoices(); save(); });
    });

    $('#q6_add').addEventListener('click', addTask);
    $('#q6_input').addEventListener('keydown', function (e) {
      // 日本語入力の変換確定中の Enter では追加しない
      if (e.key === 'Enter' && !e.isComposing && e.keyCode !== 229) {
        e.preventDefault();
        addTask();
      }
    });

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
    renderTasks();
    updateCalc();
    syncChoices();
    goto(current);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();

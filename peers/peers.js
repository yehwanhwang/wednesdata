/* 또래 100명 (Wednesdata peers), 1편 결혼.
   The Ghost page holds one HTML card: <div id="wednesdata-peers"> with the subscribe form inside it, and this script.
   Portal binds that form when the page loads, so the form has to be in the page from the start; this script keeps
   the element and moves it under the result card.

   Flow: pick age band and sex -> guess three numbers about one's peers, each revealed on a 100-square grid ->
   pick one's own situation -> a result card that can be saved as an image.

   Data: 국가데이터처, 2025 인구주택총조사 결과(표본조사), 2026-11-24. Values are copied from the data post
   /data/korea-never-married-marriage-intention-2000-2025/ (columns calc_never_married_share_2025_pct,
   calc_marriage_intention_yes_share_2025_pct, never_married_share_{year}_pct). Do not edit a number here without
   changing the data post first.

   Nothing the visitor picks is stored or sent. If the site's Google Analytics (gtag) is present, anonymous events
   are sent: start, each guess with its distance from the answer, finish, share. No age, sex or marital status. */
(function () {
  var root = document.getElementById('wednesdata-peers');
  if (!root) return;

  // [미혼 비중 %, 미혼 가운데 결혼 계획·의향 있음 %] by sex and five-year age band (2025)
  var NOW = {
    F: { '20~24': [98.7, 63.8], '25~29': [88.4, 67.0], '30~34': [56.5, 62.2], '35~39': [30.8, 49.8],
         '40~44': [19.3, 35.4], '45~49': [13.4, 23.2], '50~54': [9.0, 14.7], '55~59': [5.2, 9.4] },
    M: { '20~24': [99.4, 71.9], '25~29': [94.6, 73.2], '30~34': [73.0, 71.7], '35~39': [47.5, 63.2],
         '40~44': [31.5, 51.0], '45~49': [24.1, 39.0], '50~54': [18.4, 27.0], '55~59': [11.9, 17.5] }
  };
  // 미혼 비중 % by sex and ten-year band: the earliest census year the press release prints, and 2025
  var THEN = {
    F: { '20': [2000, 63.2, 92.9], '30': [2000, 7.5, 44.3], '40': [2010, 4.8, 16.3], '50': [2015, 3.3, 7.1] },
    M: { '20': [2000, 84.2, 96.7], '30': [2000, 19.2, 61.1], '40': [2000, 3.8, 27.7], '50': [2015, 6.4, 15.1] }
  };
  var BANDS = ['20~24', '25~29', '30~34', '35~39', '40~44', '45~49', '50~54', '55~59'];
  var SEX = { F: '여자', M: '남자' };
  var NEWSLETTER = 'https://www.wednesdata.com/population-housing-census-2025/';
  var DATA = 'https://www.wednesdata.com/data/korea-never-married-marriage-intention-2000-2025/';
  var SOURCE = '국가데이터처, 2025 인구주택총조사 결과(표본조사)';
  var C = { bg: '#1b1b1b', accent: '#ffcc00', light: '#9a9a9a', dark: '#3a3a3a', text: '#ffffff', sub: '#a8a8a8' };

  var form = root.querySelector('form[data-members-form]');
  var state = { band: null, sex: null, step: 0, guesses: [], status: null };
  var view = document.createElement('div');
  view.className = 'wp-in';
  root.innerHTML = '';
  root.appendChild(view);
  if (form) { form.hidden = true; root.appendChild(form); }
  root.setAttribute('data-ready', '');

  function track(name, params) {
    if (typeof window.gtag === 'function') window.gtag('event', name, params || {});
  }
  function who() { return state.band + '세 ' + SEX[state.sex]; }
  function decade() { return state.band.slice(0, 1) + '0'; }

  // The three questions for the chosen band and sex
  function questions() {
    var now = NOW[state.sex][state.band];
    var then = THEN[state.sex][decade()];
    var d = decade() + '대 ' + SEX[state.sex];
    return [
      { id: 'never_married',
        ask: who() + ' 100명 가운데 한 번도 결혼하지 않은 사람은 몇 명일까요?',
        answer: Math.round(now[0]),
        legend: ['결혼하지 않은 사람', '결혼한 적 있는 사람'],
        after: function (a) { return who() + ' 100명 가운데 ' + a + '명이 한 번도 결혼하지 않았습니다.'; } },
      { id: 'intention',
        ask: '결혼하지 않은 ' + who() + ' 100명 가운데 결혼할 생각이 있다는 사람은 몇 명일까요?',
        answer: Math.round(now[1]),
        legend: ['결혼할 생각이 있는 사람', '생각이 없는 사람'],
        after: function (a) { return '미혼인 ' + who() + ' 100명 가운데 ' + a + '명이 결혼할 계획이나 의향이 있다고 답했습니다.'; } },
      { id: 'past',
        ask: (2025 - then[0]) + '년 전인 ' + then[0] + '년에는 ' + d + ' 100명 가운데 몇 명이 미혼이었을까요?',
        answer: Math.round(then[1]),
        legend: [then[0] + '년에 미혼이던 사람', '결혼한 적 있던 사람'],
        after: function (a) { return then[0] + '년에는 ' + d + ' 100명 가운데 ' + a + '명이 미혼이었고, 2025년에는 ' + Math.round(then[2]) + '명입니다.'; } }
    ];
  }

  // 100 people of the chosen band and sex, split three ways. yes + no always equals the rounded 미혼 count.
  function split() {
    var now = NOW[state.sex][state.band];
    var never = Math.round(now[0]);
    var yes = Math.min(never, Math.round(now[0] * now[1] / 100));
    return { yes: yes, no: never - yes, ever: 100 - never };
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function button(label, cls, onClick) {
    var b = el('button', 'wp-btn ' + (cls || ''), label);
    b.type = 'button';
    b.addEventListener('click', onClick);
    return b;
  }
  function show(nodes) {
    view.innerHTML = '';
    nodes.forEach(function (n) { if (n) view.appendChild(n); });
    if (form) form.hidden = true;
    var top = root.getBoundingClientRect().top;
    if (top < 0 && root.scrollIntoView) root.scrollIntoView();
  }

  // 100 squares, 10 x 10, filled row by row. counts: [[n, colour], ...]; the rest stays dark.
  function grid(counts, animate) {
    var g = el('div', 'wp-grid');
    g.setAttribute('role', 'img');
    var colours = [];
    counts.forEach(function (c) { for (var i = 0; i < c[0]; i++) colours.push(c[1]); });
    for (var i = 0; i < 100; i++) {
      var cell = el('span', 'wp-cell');
      if (colours[i]) {
        if (animate) { cell.style.transitionDelay = (i * 12) + 'ms'; setColourLater(cell, colours[i]); }
        else cell.style.background = colours[i];
      }
      g.appendChild(cell);
    }
    return g;
  }
  function setColourLater(cell, colour) {
    requestAnimationFrame(function () { requestAnimationFrame(function () { cell.style.background = colour; }); });
  }
  function legend(items) {
    var l = el('p', 'wp-legend');
    items.forEach(function (it) {
      var s = el('span', 'wp-key');
      var dot = el('i'); dot.style.background = it[1];
      s.appendChild(dot); s.appendChild(document.createTextNode(it[0]));
      l.appendChild(s);
    });
    return l;
  }
  function progress(n) {
    var p = el('p', 'wp-progress', who() + ' · ' + n + ' / 4');
    return p;
  }

  // Step 0: age band and sex
  function intro() {
    var h = el('h1', 'wp-title', '또래 100명');
    var lead = el('p', 'wp-lead', '내 또래는 어떻게 살고 있을까요? 먼저 짐작해 보고, 실제 통계와 견줘 보세요. 1분이면 끝납니다.');
    var ageLabel = el('p', 'wp-label', '나이');
    var ages = el('div', 'wp-chips');
    var sexLabel = el('p', 'wp-label', '성별');
    var sexes = el('div', 'wp-chips wp-chips-2');
    var start = button('시작하기', 'wp-btn-accent', function () {
      state.step = 0; state.guesses = []; state.status = null;
      track('peers_start');
      ask();
    });
    start.disabled = true;
    function chip(label, group, key, value) {
      var b = el('button', 'wp-chip', label);
      b.type = 'button';
      b.setAttribute('aria-pressed', state[key] === value ? 'true' : 'false');
      b.addEventListener('click', function () {
        state[key] = value;
        Array.prototype.forEach.call(group.children, function (c) { c.setAttribute('aria-pressed', 'false'); });
        b.setAttribute('aria-pressed', 'true');
        start.disabled = !(state.band && state.sex);
      });
      group.appendChild(b);
    }
    BANDS.forEach(function (b) { chip(b + '세', ages, 'band', b); });
    chip('여자', sexes, 'sex', 'F');
    chip('남자', sexes, 'sex', 'M');
    start.disabled = !(state.band && state.sex);
    var note = el('p', 'wp-note', '고른 값은 저장하거나 보내지 않습니다.');
    show([el('p', 'wp-eyebrow', '웬즈데이터 · 1편 결혼'), h, lead, ageLabel, ages, sexLabel, sexes, start, note]);
  }

  // Steps 1-3: guess, then reveal
  function ask() {
    var q = questions()[state.step];
    var value = 50;
    var num = el('p', 'wp-guess');
    var slider = el('input', 'wp-slider');
    slider.type = 'range'; slider.min = 0; slider.max = 100; slider.step = 1; slider.value = value;
    slider.setAttribute('aria-label', '짐작한 사람 수');
    function paint() {
      num.textContent = slider.value + '명';
      slider.style.setProperty('--wp-fill', slider.value + '%');
    }
    slider.addEventListener('input', paint);
    paint();
    var ends = el('p', 'wp-ends');
    ends.appendChild(el('span', '', '0명')); ends.appendChild(el('span', '', '100명'));
    var go = button('확인하기', 'wp-btn-accent', function () { reveal(q, Number(slider.value)); });
    show([progress(state.step + 1), el('h2', 'wp-ask', q.ask), num, slider, ends, go]);
  }

  function reveal(q, guess) {
    var diff = Math.abs(guess - q.answer);
    state.guesses[state.step] = { guess: guess, answer: q.answer };
    track('peers_guess', { question: q.id, guess: guess, distance: guess - q.answer });
    var verdict = diff === 0 ? '정확히 맞혔어요.' : diff <= 5 ? '거의 맞혔어요. ' + diff + '명 차이입니다.'
      : guess < q.answer ? '짐작보다 ' + diff + '명 더 많습니다.' : '짐작보다 ' + diff + '명 더 적습니다.';
    var big = el('p', 'wp-answer');
    big.appendChild(el('strong', '', q.answer + '명'));
    big.appendChild(el('span', '', '내 짐작 ' + guess + '명'));
    var last = state.step === 2;
    var next = button(last ? '내 자리 보기' : '다음 문제', 'wp-btn-accent', function () {
      state.step += 1;
      if (last) mine(); else ask();
    });
    show([progress(state.step + 1), el('h2', 'wp-ask wp-ask-done', q.ask), big, el('p', 'wp-verdict', verdict),
      grid([[q.answer, C.accent]], true), legend([[q.legend[0], C.accent], [q.legend[1], C.dark]]),
      el('p', 'wp-after', q.after(q.answer)), next]);
  }

  // Step 4: the visitor's own situation
  function mine() {
    var opts = [['ever', '결혼한 적이 있어요'], ['yes', '미혼이고, 결혼할 생각이 있어요'], ['no', '미혼이고, 결혼할 생각이 없어요']];
    var list = el('div', 'wp-options');
    opts.forEach(function (o) {
      list.appendChild(button(o[1], 'wp-btn-option', function () { state.status = o[0]; result(); }));
    });
    show([progress(4), el('h2', 'wp-ask', '지금 당신은 어느 쪽인가요?'), list,
      el('p', 'wp-note', '또래 100명 가운데 내 자리를 찾는 데만 씁니다.')]);
  }

  var GROUP = { ever: '결혼한 적 있음', yes: '미혼 · 결혼할 생각 있음', no: '미혼 · 결혼할 생각 없음' };
  function cardModel() {
    var s = split();
    var order = ['yes', 'no', 'ever'];
    var others = [C.light, '#5e5e5e'];
    var counts = order.map(function (k) { return [s[k], k === state.status ? C.accent : others.shift(), k]; });
    var avg = Math.round(state.guesses.reduce(function (t, g) { return t + Math.abs(g.guess - g.answer); }, 0) / state.guesses.length);
    return { counts: counts, mine: s[state.status], avg: avg };
  }

  function result() {
    var m = cardModel();
    track('peers_finish');
    var card = el('div', 'wp-card');
    card.appendChild(el('p', 'wp-card-eyebrow', '또래 100명 · ' + who()));
    var head = el('p', 'wp-card-head');
    // A group that rounds to 0 of 100 still has people in it (55~59세 여자, 미혼·생각 있음 is 0.5%)
    head.appendChild(document.createTextNode('100명 가운데 '));
    head.appendChild(el('strong', '', m.mine ? m.mine + '명' : '1명'));
    head.appendChild(document.createTextNode(m.mine ? '이' : '이 안 되는'));
    head.appendChild(el('br'));
    head.appendChild(document.createTextNode(m.mine ? '나와 같은 자리에 있습니다' : '드문 자리에 있습니다'));
    card.appendChild(head);
    card.appendChild(grid(m.counts.map(function (c) { return [c[0], c[1]]; }), true));
    var rows = el('ul', 'wp-card-rows');
    m.counts.forEach(function (c) {
      var li = el('li', c[2] === state.status ? 'wp-me' : '');
      var dot = el('i'); dot.style.background = c[1];
      li.appendChild(dot);
      li.appendChild(el('span', '', GROUP[c[2]] + (c[2] === state.status ? ' (나)' : '')));
      li.appendChild(el('b', '', c[0] + '명'));
      rows.appendChild(li);
    });
    card.appendChild(rows);
    card.appendChild(el('p', 'wp-card-guess', m.avg === 0 ? '또래를 세 문제 모두 정확히 짐작했어요' : '또래를 평균 ' + m.avg + '명 차이로 짐작했어요'));
    card.appendChild(el('p', 'wp-card-source', '출처: ' + SOURCE + ' · wednesdata.com'));

    var actions = el('div', 'wp-actions');
    var done = el('p', 'wp-done');
    done.setAttribute('aria-live', 'polite');
    var shot = el('div', 'wp-shot');
    actions.appendChild(button('이미지로 저장', 'wp-btn-accent', function () { save(m, done, shot); }));
    actions.appendChild(button('링크 복사', 'wp-btn-line', function () { copy(done); }));

    var more = el('div', 'wp-more');
    more.appendChild(el('h3', '', '결혼할 생각이 있는 사람이 이렇게 많은데, 왜 아직일까요?'));
    var p = el('p');
    var a = el('a', '', '결혼 안 하는 걸까, 못 하는 걸까');
    a.href = NEWSLETTER;
    p.appendChild(document.createTextNode('이 숫자를 따라가 본 글이 있습니다. '));
    p.appendChild(a);
    more.appendChild(p);
    var sub = el('div', 'wp-signup');
    sub.appendChild(el('h3', '', '다음 편은 집과 돈입니다'));
    sub.appendChild(el('p', '', '새 편이 나오면 메일로 알려 드립니다. 매주 수요일 아침에는 차트 한 장을 보냅니다.'));
    var again = button('다른 나이로 다시 하기', 'wp-btn-text', intro);
    var src = el('p', 'wp-source');
    var d = el('a', '', '성·연령별 미혼 비중·결혼 의향 데이터');
    d.href = DATA;
    src.appendChild(document.createTextNode('숫자는 ' + SOURCE + '(2025년 11월 1일 기준)에서 가져왔습니다. 미혼은 한 번도 결혼하지 않은 사람이고, 결혼할 생각은 19세 이상 미혼에게 계획이나 의향이 있는지 물은 값입니다. 100명으로 옮기며 반올림했습니다. '));
    src.appendChild(d);

    show([card, actions, done, shot, more, sub, again, src]);
    if (form) { form.hidden = false; sub.appendChild(form); }
  }

  function copy(done) {
    var url = location.origin + location.pathname;
    track('peers_share', { method: 'link' });
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(function () { done.textContent = '링크를 복사했습니다.'; },
        function () { done.textContent = url; });
    } else done.textContent = url;
  }

  // The result card as a 1080 x 1350 PNG, drawn on a canvas (no library). Shared through the share sheet where the
  // browser can share files, otherwise downloaded. The image is also shown under the buttons, because in-app
  // browsers (KakaoTalk, Instagram) often block both; there a long press on the image saves it.
  function save(m, done, shot) {
    track('peers_share', { method: 'image' });
    var W = 1080, H = 1350, pad = 84;
    var cv = document.createElement('canvas');
    cv.width = W; cv.height = H;
    var x = cv.getContext('2d');
    var font = '"Spoqa Han Sans Neo", "Apple SD Gothic Neo", "Noto Sans KR", sans-serif';
    x.fillStyle = C.bg; x.fillRect(0, 0, W, H);
    x.textBaseline = 'alphabetic';
    x.fillStyle = C.sub; x.font = '500 34px ' + font;
    x.fillText('또래 100명 · ' + who(), pad, 128);
    x.fillStyle = C.text; x.font = '700 64px ' + font;
    var first = '100명 가운데 ';
    x.fillText(first, pad, 232);
    var w1 = x.measureText(first).width;
    var count = m.mine ? m.mine + '명' : '1명';
    x.fillStyle = C.accent; x.fillText(count, pad + w1, 232);
    var w2 = x.measureText(count).width;
    x.fillStyle = C.text; x.fillText(m.mine ? '이' : '이 안 되는', pad + w1 + w2, 232);
    x.fillText(m.mine ? '나와 같은 자리에 있습니다' : '드문 자리에 있습니다', pad, 316);
    // grid: 10 x 10, row by row, centred
    var colours = [];
    m.counts.forEach(function (c) { for (var i = 0; i < c[0]; i++) colours.push(c[1]); });
    var cell = 56, gap = 10, top = 364, left = (W - (cell * 10 + gap * 9)) / 2;
    for (var i = 0; i < 100; i++) {
      var cx = left + (i % 10) * (cell + gap), cy = top + Math.floor(i / 10) * (cell + gap);
      x.fillStyle = colours[i] || C.dark;
      rounded(x, cx, cy, cell, cell, 8); x.fill();
    }
    var y = top + cell * 10 + gap * 9 + 62;
    m.counts.forEach(function (c) {
      var me = c[2] === state.status;
      x.fillStyle = c[1]; rounded(x, pad, y - 28, 32, 32, 6); x.fill();
      x.fillStyle = me ? C.text : '#cfcfcf'; x.font = (me ? '700 ' : '400 ') + '34px ' + font;
      x.textAlign = 'left'; x.fillText(GROUP[c[2]] + (me ? ' (나)' : ''), pad + 52, y);
      x.textAlign = 'right'; x.font = '700 34px ' + font; x.fillStyle = me ? C.accent : '#cfcfcf';
      x.fillText(c[0] + '명', W - pad, y);
      x.textAlign = 'left';
      y += 54;
    });
    x.fillStyle = C.sub; x.font = '400 24px ' + font;
    x.fillText('출처: ' + SOURCE, pad, H - 104);
    x.fillStyle = C.text; x.font = '700 30px ' + font;
    x.fillText('웬즈데이터', pad, H - 56);
    x.fillStyle = C.sub; x.font = '400 24px ' + font; x.textAlign = 'right';
    x.fillText('wednesdata.com', W - pad, H - 56);
    x.textAlign = 'left';

    cv.toBlob(function (blob) {
      if (!blob) { done.textContent = '이미지를 만들지 못했습니다.'; return; }
      var url = URL.createObjectURL(blob);
      var img = el('img');
      img.src = url; img.alt = '또래 100명 결과 카드';
      shot.innerHTML = ''; shot.appendChild(img);
      done.textContent = '저장되지 않으면 아래 이미지를 길게 눌러 저장하세요.';
      var file = null;
      try { file = new File([blob], 'wednesdata-peers.png', { type: 'image/png' }); } catch (e) {}
      if (file && navigator.canShare && navigator.canShare({ files: [file] })) {
        navigator.share({ files: [file], title: '또래 100명' }).catch(function () {});
        return;
      }
      var a = document.createElement('a');
      a.href = url; a.download = 'wednesdata-peers.png';
      document.body.appendChild(a); a.click(); a.remove();
    }, 'image/png');
  }
  function rounded(x, l, t, w, h, r) {
    x.beginPath();
    x.moveTo(l + r, t); x.arcTo(l + w, t, l + w, t + h, r); x.arcTo(l + w, t + h, l, t + h, r);
    x.arcTo(l, t + h, l, t, r); x.arcTo(l, t, l + w, t, r); x.closePath();
  }

  intro();
})();

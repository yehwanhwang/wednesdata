/* 일자리 전망(/job-outlook/wef-2027…) 글에 '내 직업 찾기' 검색창을 넣는다.
   Ghost 코드 주입(footer)에서 불러온다. 대표 이미지 바로 아래에 들어가고, 검색 사전은 같은 폴더의 jobs.json이다.
   직업 쪽에는 '비슷한 직업' 목록 다음에 공유 칸도 넣고, 글 끝의 구독 문단과 버튼을 직업별 알림 칸으로 바꾼다.
   jobs.json을 읽지 못하면 아무것도 넣지 않는다(글에 있던 검색 링크와 목록, 구독 버튼은 그대로 작동). */
(function () {
  if (!/^\/job-outlook\/wef-2027/.test(location.pathname) || !window.fetch) return;
  var me = document.currentScript;
  var base = me && me.src ? me.src.replace(/[^\/]*$/, '') : 'https://yehwanhwang.github.io/wednesdata/home/job-search/';
  var HUB = '/job-outlook/wef-2027/';
  var MAX = 5;
  // 사전에 없는 직함을 클로드에게 물어보는 중계 서버(worker/job-match). 비워 두면 묻지 않는다
  var ASK = 'https://wednesdata-job-match.yehwan-hwang.workers.dev/';
  var VAGUE = ['매니저', '관리자', '팀장', '부장', '과장', '이사', '기획', '기획자', '엔지니어', '사무직', '알바', '아르바이트', '담당자', '운영', '강사', '연구원', '디자인', '컨설팅', '스타트업',
    '회사', '회사원', '직원', '기술자', '프로', '딜러', '교육', '서비스', '공무원', '행정'];

  var css =
    '.wdjs{margin:28px 0 8px;padding:0;color:#1b1b1b;font-size:16px;line-height:1.6;word-break:keep-all}' +
    '.wdjs *{box-sizing:border-box}' +
    '.wdjs label{display:block;margin:0 0 10px;font-size:20px;font-weight:700;line-height:1.4}' +
    '.wdjs input{display:block;width:100%;height:54px;margin:0;padding:0 16px;border:2px solid #1b1b1b;border-radius:8px;background:#fff;color:#1b1b1b;font:inherit;font-size:17px;-webkit-appearance:none;appearance:none}' +
    '.wdjs input::placeholder{color:#767676;opacity:1}' +
    '.wdjs input:focus{outline:3px solid #ffcc00;outline-offset:0}' +
    '.wdjs-note{margin:14px 0 0;color:#5c5c5c;font-size:15px}' +
    '.wdjs ul{list-style:none;margin:6px 0 0;padding:0}' +
    '.wdjs li{margin:0;padding:0;border-bottom:1px solid #e3e3e3}' +
    '.wdjs li a{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:13px 2px;color:#1b1b1b;text-decoration:none}' +
    '.wdjs li a:hover b,.wdjs li a:focus-visible b{text-decoration:underline}' +
    '.wdjs li b{font-weight:700}' +
    '.wdjs li span{flex:none;color:#5c5c5c;font-size:15px}' +
    '.wdjs-all{color:#1b1b1b;font-weight:700;text-decoration:underline}' +
    '.gh-content>.wdjs-share{margin:44px 0 0;padding:26px 24px 24px;background:#ffcc00;color:#1b1b1b;font-size:16px;line-height:1.6;word-break:keep-all}' +
    '.wdjs-share strong{display:block;font-size:22px;line-height:1.4}' +
    '.wdjs-share strong span{white-space:nowrap}' +
    '.wdjs-share p{margin:6px 0 18px}' +
    '.wdjs-share div{display:flex;flex-wrap:wrap;gap:10px}' +
    '.wdjs-share button{height:48px;margin:0;padding:0 20px;border:2px solid #1b1b1b;border-radius:6px;background:transparent;color:#1b1b1b;font:inherit;font-weight:700;line-height:1;cursor:pointer}' +
    '.wdjs-share button:first-child{background:#1b1b1b;color:#fff}' +
    '.wdjs-share button:focus-visible{outline:3px solid #fff;outline-offset:2px}' +
    '.gh-content>.wdjs-alert{margin:44px 0 0;padding:26px 24px 24px;background:#f4f4f4;color:#1b1b1b;font-size:16px;line-height:1.6;word-break:keep-all}' +
    '.wdjs-alert strong{display:block;font-size:22px;line-height:1.4}' +
    '.wdjs-alert p{margin:6px 0 18px}' +
    '.wdjs-alert form{display:flex;gap:10px;margin:0}' +
    '.wdjs-alert input{flex:1 1 auto;min-width:0;height:48px;margin:0;padding:0 14px;border:2px solid #1b1b1b;border-radius:6px;background:#fff;color:#1b1b1b;font:inherit;-webkit-appearance:none;appearance:none}' +
    '.wdjs-alert input::placeholder{color:#767676;opacity:1}' +
    '.wdjs-alert input:focus,.wdjs-alert button:focus-visible{outline:3px solid #ffcc00;outline-offset:0}' +
    '.wdjs-alert button{flex:none;height:48px;margin:0;padding:0 20px;border:0;border-radius:6px;background:#1b1b1b;color:#fff;font:inherit;font-weight:700;line-height:1;cursor:pointer}' +
    '.wdjs-alert button:disabled{opacity:.6;cursor:default}' +
    '.wdjs-alert .wdjs-said{margin:12px 0 0}' +
    '.wdjs-alert .wdjs-said:empty{display:none}' +
    '@media(max-width:480px){.wdjs-share strong,.wdjs-alert strong{font-size:20px}.wdjs-share button{flex:1 1 auto;padding:0 14px}.wdjs-alert form{flex-direction:column}.wdjs-alert input{flex:none;width:100%}}';

  var S = 0xAC00, L = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ', V = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ',
    T = ['', 'ㄱ', 'ㄲ', 'ㄱㅅ', 'ㄴ', 'ㄴㅈ', 'ㄴㅎ', 'ㄷ', 'ㄹ', 'ㄹㄱ', 'ㄹㅁ', 'ㄹㅂ', 'ㄹㅅ', 'ㄹㅌ', 'ㄹㅍ', 'ㄹㅎ', 'ㅁ', 'ㅂ', 'ㅂㅅ', 'ㅅ', 'ㅆ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'];
  function norm(s) { return s.normalize('NFC').toLowerCase().replace(/[\s·,.\/()&\-]+/g, ''); }
  // 한글을 자모로 풀어, 글자를 다 치기 전('개바')에도 '개발자'가 걸리게 한다
  function jamo(s) {
    return s.replace(/[가-힣]/g, function (c) {
      var n = c.charCodeAt(0) - S;
      return L[Math.floor(n / 588)] + V[Math.floor(n % 588 / 28)] + T[n % 28];
    });
  }
  // 소리가 같아 자주 바꿔 적는 모음을 하나로 본다(게발자 = 개발자)
  function sound(j) { return j.replace(/ㅔ/g, 'ㅐ').replace(/ㅖ/g, 'ㅒ').replace(/[ㅚㅞ]/g, 'ㅙ'); }
  // 자모 하나를 잘못 치거나, 빠뜨리거나, 더 치거나, 앞뒤를 바꿔 친 정도인지 본다
  function oneOff(a, b) {
    if (a === b || Math.abs(a.length - b.length) > 1) return a === b;
    var i = 0, x = a.length, y = b.length;
    while (i < x && i < y && a[i] === b[i]) i++;
    while (x > i && y > i && a[x - 1] === b[y - 1]) { x--; y--; }
    if (x - i <= 1 && y - i <= 1) return true;
    return x - i === 2 && y - i === 2 && a[i] === b[i + 1] && a[i + 1] === b[i];
  }
  function pairs(s) { var o = []; for (var i = 0; i < s.length - 1; i++) o.push(s.slice(i, i + 2)); return o; }
  function alike(a, b) {
    var x = pairs(a), y = pairs(b), n = x.length + y.length, hit = 0;
    x.forEach(function (p) { var i = y.indexOf(p); if (i > -1) { hit++; y.splice(i, 1); } });
    return n ? 2 * hit / n : 0;
  }

  function index(data) {
    var list = data.terms.map(function (t) { return { name: t[0], k: norm(t[0]), jobs: t[1], same: t[2] }; });
    data.jobs.forEach(function (j, i) {
      var names = j[0].split('·');
      if (names.length > 1) names.push(j[0]);
      names.forEach(function (n) { list.push({ name: n, k: norm(n), jobs: [i], same: 1 }); });
      var inside = j[0].match(/^(.*)\((.*)\)(.*)$/); // 인사(HR) 담당자 → 인사 담당자
      if (inside) list.push({ name: inside[1] + inside[3], k: norm(inside[1] + inside[3]), jobs: [i], same: 1 });
    });
    list.forEach(function (t) { t.j = jamo(t.k); t.s = sound(t.j); });
    return list;
  }

  /* kind: asking(클로드에게 묻는 중), claude(클로드가 고름), same(같은 일), typo(오타를 바로잡음), near(보고서에 없어 가까운 직업), maybe(비슷한 이름), none(가까운 직업도 없음), miss(못 찾음) */
  function search(list, text) {
    var q = norm(text), qj = jamo(q), qs = sound(qj), out = [], kind = 'miss';
    if (!q) return { kind: 'empty', jobs: [] };
    function push(ts) { ts.forEach(function (t) { t.jobs.forEach(function (i) { if (out.indexOf(i) < 0) out.push(i); }); }); }
    function typo(ts) {
      push(ts);
      return { kind: 'typo', jobs: out.slice(0, MAX), name: ts[0].name, same: ts[0].same };
    }
    var exact = list.filter(function (t) { return t.k === q; });
    if (exact.length) {
      if (!exact[0].jobs.length) return { kind: 'none', jobs: [] };
      push(exact);
      return { kind: exact[0].same ? 'same' : 'near', jobs: out.slice(0, MAX) };
    }
    // 짧은 말은 한 글자만 달라도 다른 직업(목사, 목수)이라 소리가 같은 모음만 바로잡는다
    var fixed = list.filter(function (t) { return t.jobs.length && t.s === qs; });
    if (fixed.length) return typo(fixed);
    var starts = list.filter(function (t) { return t.jobs.length && t.s.indexOf(qs) === 0; })
      .sort(function (a, b) { return a.k.length - b.k.length; });
    if (starts.length) { push(starts); return { kind: 'typing', jobs: out.slice(0, MAX) }; }
    if (qs.length > 5) {
      fixed = list.filter(function (t) { return t.jobs.length && t.s.length > 5 && oneOff(t.s, qs); });
      // 후보가 여럿이면 길이가 같은 것(글자를 잘못 친 것)을 먼저 본다
      var swapped = fixed.filter(function (t) { return t.s.length === qs.length; });
      if (swapped.length) fixed = swapped;
      if (fixed.length && fixed.every(function (t) { return t.k === fixed[0].k; })) return typo(fixed);
    }
    // '3년차 백엔드 개발자'처럼 아는 이름이 안에 들어 있으면 그 이름을 쓴다. '매니저'처럼 어디에나 붙는 말은 맨 나중이다
    var words = text.trim().split(/[\s·,.\/()&\-]+/).map(function (w) {
      var k = norm(w), cut = k.replace(/(팀장|팀원|팀|부서|담당자|담당|업무|회사|사원|직원)$/, '');
      if (cut.length < 2) cut = k;
      var cs = sound(jamo(cut)), known = list.filter(function (t) { return t.s === cs; });
      return known.length && !known.some(function (t) { return t.k === cut; }) ? known[0].k : cut;
    }).filter(function (w) { return w.length > 1; });
    var inside = list.filter(function (t) {
      if (words.indexOf(t.k) > -1) return true;
      var at = q.lastIndexOf(t.k), min = /^[a-z0-9]+$/.test(t.k) ? 4 : 3;
      return t.k.length > 1 && at > -1 && (t.k.length >= min || (at + t.k.length === q.length && min === 3));
    });
    var strong = inside.filter(function (t) { return VAGUE.indexOf(t.k) < 0; });
    if (!strong.length) {
      strong = list.filter(function (t) {
        return t.jobs.length && words.some(function (w) { return VAGUE.indexOf(w) < 0 && t.k.indexOf(w) === 0; });
      }).sort(function (a, b) { return a.k.length - b.k.length; }).slice(0, 1);
    }
    if (!strong.length) strong = inside;
    strong.sort(function (a, b) { return b.k.length - a.k.length; });
    if (strong.length) {
      if (!strong[0].jobs.length) return { kind: 'none', jobs: [] };
      push(strong.filter(function (t) { return t.k.length === strong[0].k.length; }));
      return { kind: 'near', jobs: out.slice(0, MAX) };
    }
    if (q.length > 1) {
      var has = list.filter(function (t) { return t.jobs.length && t.j.indexOf(qj) > -1; })
        .sort(function (a, b) { return a.k.length - b.k.length; });
      if (has.length) { push(has); return { kind: 'typing', jobs: out.slice(0, MAX) }; }
      var close = list.map(function (t) { return { s: t.jobs.length ? alike(qj, t.j) : 0, t: t }; })
        .filter(function (x) { return x.s >= 0.7; }).sort(function (a, b) { return b.s - a.s; }).slice(0, 3);
      if (close.length) { push(close.map(function (x) { return x.t; })); kind = 'maybe'; }
    }
    return { kind: kind, jobs: out.slice(0, 3) };
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }

  function track(name, data) { if (typeof window.gtag === 'function') window.gtag('event', name, data); }

  function here(data) {
    var slug = location.pathname.split('/')[2];
    return data.jobs.filter(function (j) { return j[1] === slug; })[0];
  }

  // 막 읽은 직업의 판정을 '내 직업은 이렇대요'로 공유하게 한다. 직업군 목록 앞, 결과를 다 본 자리에 넣는다
  function share(data, article) {
    var job = here(data), before;
    Array.prototype.forEach.call(article.querySelectorAll('.gh-content > h3'), function (h) {
      if (!before && /의 전망$/.test(h.textContent.trim())) before = h;
    });
    if (!job || !before) return;
    var url = location.origin + '/job-outlook/' + job[1] + '/?ref=share';
    // 판정을 친구에게 말하듯 잇는다. '채용 중'과 '채용 동결'은 '이래요'로 자연스럽다
    var says = {
      '인재 쟁탈전': ['내 직업을 두고 ', '인재 쟁탈전이 벌어진대요'],
      '채용 한파': ['내 직업에 ', '채용 한파가 온대요'],
      '채용 빙하기': ['내 직업에 ', '채용 빙하기가 온대요']
    }[job[3]] || ['내 직업은 ', job[3] + '이래요'];
    // 받은 사람이 그대로 올리거나 고쳐 쓸 글. 링크드인 글쓰기 창과 휴대폰 공유 창에 채워 넣는다
    var text = says.join('') + '.\n세계경제포럼(WEF) 보고서를 보니 ' + job[0] + ' 일자리는 2032년까지 ' +
      (job[2] ? Math.abs(job[2]) + '% ' + (job[2] > 0 ? '늘어날' : '줄어들') : '지금과 거의 같을') + ' 전망입니다.\n\n여러분의 직업은 어떨까요?';
    var phone = window.matchMedia('(pointer: coarse)').matches;

    var box = el('aside', 'wdjs-share'), row = el('div');
    var head = el('strong', '', '“' + says[0]), verdict = el('span', '', says[1] + '”');
    head.appendChild(verdict); box.appendChild(head);
    box.appendChild(el('p', '', '친구의 직업은 어떨까요? 내 결과를 보내고 물어보세요.'));
    function button(label, method, run) {
      var b = el('button', '', label);
      b.type = 'button';
      b.addEventListener('click', function () {
        track('share', { method: method, content_type: 'job', item_id: job[0] });
        run(b);
      });
      row.appendChild(b);
    }
    function copied(b) {
      b.textContent = '복사했습니다';
      setTimeout(function () { b.textContent = '링크 복사'; }, 2000);
    }
    function copy(b) {
      // 앱 안 브라우저에서는 clipboard가 막혀 있을 수 있다
      function old() {
        var t = el('textarea'); t.value = url; t.style.cssText = 'position:fixed;top:0;opacity:0';
        document.body.appendChild(t); t.select();
        var ok = false;
        try { ok = document.execCommand('copy'); } catch (e) { /* 아래에서 주소를 보여 준다 */ }
        t.remove();
        if (ok) return copied(b);
        var shown = box.querySelector('p');
        shown.textContent = url; shown.style.userSelect = 'all'; shown.style.wordBreak = 'break-all';
      }
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { copied(b); }, old);
      else old();
    }
    // 휴대폰에서는 공유 창에서 고른 앱이 글과 링크를 받아 바로 열린다. 링크드인 웹 주소로는 앱이 열리지 않는다
    if (navigator.share && phone) {
      button('공유하기', 'native', function () { navigator.share({ text: text, url: url }).catch(function () {}); });
      button('링크 복사', 'copy', copy);
    } else {
      button('링크 복사', 'copy', copy);
      button('링크드인에 올리기', 'linkedin', function () {
        // PC의 글쓰기 창만 글을 받는다. 공유 창이 없는 휴대폰(앱 안 브라우저)에서는 링크만 넘기는 공식 주소를 쓴다
        window.open(phone ? 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(url)
          : 'https://www.linkedin.com/feed/?shareActive=true&text=' + encodeURIComponent(text + '\n' + url), '_blank', 'noopener');
      });
    }
    box.appendChild(row);
    before.parentNode.insertBefore(box, before);
  }

  // 글 끝의 뉴스레터 소개와 구독 버튼을 '이 직업의 새 숫자가 나오면 메일로'로 바꾼다. 가입한 사람에게는 '직업: 이름' 라벨이 붙는다
  function alertMe(data, article) {
    var job = here(data), link = article.querySelector('.gh-content > .kg-button-card a[href$="#/portal/signup/free"]');
    if (!job || !link) return;
    var card = link.parentNode, intro = card.previousElementSibling;
    var box = el('aside', 'wdjs-alert'), form = el('form'), input = el('input'), send = el('button', '', '메일로 받기');
    var said = el('p', 'wdjs-said');
    box.appendChild(el('strong', '', job[0] + '의 새 숫자가 나오면 메일로 보내 드립니다'));
    box.appendChild(el('p', '', '이 직업의 숫자가 담긴 자료가 나올 때 알려 드리고, 매주 수요일 아침에는 커리어 트렌드를 숫자로 읽는 뉴스레터 웬즈데이터를 보내 드립니다.'));
    input.type = 'email'; input.name = 'email'; input.required = true; input.autocomplete = 'email';
    input.placeholder = '이메일 주소'; input.setAttribute('aria-label', '이메일 주소');
    send.type = 'submit'; said.setAttribute('role', 'status');
    form.appendChild(input); form.appendChild(send); box.appendChild(form); box.appendChild(said);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      send.disabled = true; send.textContent = '보내는 중…'; said.textContent = '';
      join(input.value.trim(), '직업: ' + job[0]).then(function () {
        track('job_alert', { item_id: job[0] });
        form.remove();
        said.textContent = '메일을 보냈습니다. 받은편지함에서 메일 속 링크를 눌러야 구독이 끝납니다.';
      }, function () {
        send.disabled = false; send.textContent = '메일로 받기';
        said.textContent = '메일을 보내지 못했습니다. 주소를 확인하고 다시 눌러 주세요.';
      });
    });
    card.parentNode.insertBefore(box, card);
    card.remove();
    if (intro && intro.tagName === 'P') intro.remove();
  }

  // Ghost의 Portal은 페이지가 열릴 때 있던 폼에만 가입 처리를 붙인다. 나중에 넣은 폼이라 Portal과 같은 주소로 직접 보낸다
  function join(email, label) {
    var body = { email: email, emailType: 'signup', labels: [label], autoRedirect: true };
    try {
      var seen = JSON.parse(sessionStorage.getItem('ghost-history'));
      if (Array.isArray(seen)) body.urlHistory = seen; // 어느 글을 보고 가입했는지
    } catch (e) { /* 없어도 가입은 된다 */ }
    function ok(r) { return r.ok ? r : Promise.reject(r.status); }
    return fetch('/members/api/integrity-token/').then(ok).then(function (r) { return r.text(); }).then(function (token) {
      body.integrityToken = token;
      return fetch('/members/api/send-magic-link/', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    }).then(ok);
  }

  function start(data) {
    var article = document.querySelector('.gh-article');
    var image = article && article.querySelector('.gh-article-image');
    var header = article && article.querySelector('.gh-article-header');
    if (!header || document.querySelector('.wdjs')) return;
    var list = index(data);

    var style = el('style'); style.textContent = css; document.head.appendChild(style);
    var box = el('div', 'wdjs');
    box.setAttribute('role', 'search');
    var label = el('label', '', '내 직업은 어떨까?'); label.htmlFor = 'wdjs-q';
    var input = el('input');
    input.id = 'wdjs-q'; input.type = 'search'; input.autocomplete = 'off'; input.maxLength = 40;
    input.placeholder = '예: 백엔드 개발자, 마케터, 간호사';
    input.setAttribute('enterkeyhint', 'search');
    var live = el('div'); live.setAttribute('aria-live', 'polite');
    box.appendChild(label); box.appendChild(input); box.appendChild(live);
    if (image) image.parentNode.insertBefore(box, image.nextSibling); else header.appendChild(box);
    share(data, article);
    alertMe(data, article);

    // 받침이 있으면 '과', 없거나 한글이 아니면 '와'
    function wa(word) {
      var c = word.charCodeAt(word.length - 1) - 0xAC00;
      return c >= 0 && c < 11172 && c % 28 ? '과' : '와';
    }
    function ro(word) {
      var c = word.charCodeAt(word.length - 1) - 0xAC00;
      return c >= 0 && c < 11172 && c % 28 && c % 28 !== 8 ? '으로' : '로';
    }
    function render(found) {
      var word = input.value.trim(), r = found || search(list, word);
      live.textContent = '';
      if (r.kind === 'empty') return r;
      var note = '';
      if (r.kind === 'near') note = '보고서에 ‘' + word + '’ 항목은 따로 없어, 하는 일이 가까운 직업을 보여 드립니다.';
      if (r.kind === 'typo') note = '‘' + word + '’ 대신 ‘' + r.name + '’' + ro(r.name) + ' 찾았습니다.' + (r.same ? '' : ' 보고서에 따로 없어, 하는 일이 가까운 직업을 보여 드립니다.');
      if (r.kind === 'asking') note = '가까운 직업을 찾고 있습니다…';
      if (r.kind === 'claude') note = '보고서에 ‘' + word + '’ 항목은 따로 없어, 클로드(AI)가 고른 가까운 직업을 보여 드립니다.';
      if (r.kind === 'maybe') note = '혹시 이런 직업인가요?';
      if (r.kind === 'none') note = '보고서가 다룬 158개 직업에는 ‘' + word + '’' + wa(word) + ' 가까운 직업이 없습니다. ';
      if (r.kind === 'miss') note = '‘' + word + '’' + wa(word) + ' 맞는 직업을 찾지 못했습니다. 다른 이름으로 적거나 ';
      if (note) {
        var p = el('p', 'wdjs-note', note);
        if (r.kind === 'none' || r.kind === 'miss') {
          var all = el('a', 'wdjs-all', r.kind === 'none' ? '전체 목록 보기' : '전체 목록에서 찾아보세요');
          all.href = HUB; p.appendChild(all);
        }
        live.appendChild(p);
      }
      if (r.jobs.length) {
        var ul = el('ul');
        r.jobs.forEach(function (i) {
          var j = data.jobs[i], li = el('li'), a = el('a');
          a.href = '/job-outlook/' + j[1] + '/';
          a.appendChild(el('b', '', j[0]));
          a.appendChild(el('span', '', j[3] + ' ' + (j[2] > 0 ? '+' : j[2] < 0 ? '−' : '') + Math.abs(j[2]) + '%'));
          a.addEventListener('click', function () { searched(word, r); log('job_search_click', word, r.kind, j[0]); });
          li.appendChild(a); ul.appendChild(li);
        });
        live.appendChild(ul);
        if (r.kind === 'near' || r.kind === 'maybe' || r.kind === 'typo' || r.kind === 'claude') {
          var more = el('p', 'wdjs-note', '찾는 직업이 아닌가요? '), hub = el('a', 'wdjs-all', '전체 목록 보기');
          hub.href = HUB; more.appendChild(hub); live.appendChild(more);
        }
      }
      return r;
    }
    // 입력이 1.5초 멈추면 job_search, 결과를 누르면 job_search_click을 GA4에 남긴다. 둘의 차이가 찾고도 누르지 않은 검색이다
    var timer, sent = {};
    function log(name, word, kind, job) {
      var data = { search_term: word.slice(0, 40), match: kind };
      if (job) data.job = job;
      track(name, data);
    }
    function searched(word, r) {
      clearTimeout(timer);
      if (r.kind === 'empty' || sent[word]) return;
      sent[word] = 1;
      log('job_search', word, r.kind);
    }
    var answers = {};
    function ask(word) {
      if (answers[word]) return Promise.resolve(answers[word]);
      var stop = window.AbortController ? new AbortController() : null;
      var limit = setTimeout(function () { if (stop) stop.abort(); }, 10000);
      return fetch(ASK, { method: 'POST', body: word, headers: { 'Content-Type': 'text/plain' }, signal: stop ? stop.signal : undefined })
        .then(function (res) { return res.ok ? res.json() : Promise.reject(res.status); })
        .then(function (body) {
          var jobs = body.jobs.map(function (s) {
            for (var i = 0; i < data.jobs.length; i++) if (data.jobs[i][1] === s) return i;
            return -1;
          }).filter(function (i) { return i > -1; });
          return (answers[word] = jobs.length ? { kind: 'claude', jobs: jobs } : { kind: 'none', jobs: [] });
        })
        .then(function (r) { clearTimeout(limit); return r; }, function (e) { clearTimeout(limit); throw e; });
    }
    input.addEventListener('input', function () {
      var word = input.value.trim(), r = search(list, word);
      clearTimeout(timer);
      if (r.kind !== 'miss' && r.kind !== 'maybe') {
        render(r);
        timer = setTimeout(function () { searched(word, r); }, 1500);
        return;
      }
      // 사전에 뚜렷한 답이 없으면 '없다'고 먼저 말하지 않는다. 다 적었다고 볼 만큼(0.8초) 멈추면 클로드에게 묻고,
      // 그 답도 없을 때만 못 찾았다고 한다. 답이 오기 전에 글자를 바꾸면 그 답은 버린다
      render({ kind: 'asking', jobs: [] });
      timer = setTimeout(function () {
        var can = ASK && word.length > 1 && word.length <= 40 && !/[ㄱ-ㅎㅏ-ㅣ]/.test(word);
        (can ? ask(word) : Promise.resolve(r)).catch(function () { return r; }).then(function (answer) {
          if (input.value.trim() !== word) return;
          render(answer);
          searched(word, answer);
        });
      }, 800);
    });
    input.addEventListener('keydown', function (e) {
      if (e.key !== 'Enter' || e.isComposing) return;
      var first = live.querySelector('ul a');
      if (first) first.click();
    });
    function go(e) {
      if (e) e.preventDefault();
      input.focus({ preventScroll: true });
      box.scrollIntoView({ block: 'start', behavior: 'smooth' });
    }
    box.style.scrollMarginTop = '16px';
    // 휴대폰에서는 자판이 화면 절반을 덮으므로 검색창을 맨 위로 올려 결과가 보이게 한다
    input.addEventListener('focus', function () {
      if (window.innerWidth < 768) setTimeout(function () { box.scrollIntoView({ block: 'start', behavior: 'smooth' }); }, 250);
    });
    // 카드의 '내 직업은 어떨까? →'와 본문의 검색 링크를 누르면 이 검색창으로 온다
    var pic = image && image.querySelector('img');
    if (pic) {
      pic.style.cursor = 'pointer';
      // 테마의 이미지 확대보다 먼저 받는다
      image.addEventListener('click', function (e) { e.stopPropagation(); go(e); }, true);
    }
    Array.prototype.forEach.call(article.querySelectorAll('a[href$="#/search"]'), function (a) {
      a.addEventListener('click', function (e) { e.stopPropagation(); go(e); }, true);
    });
  }

  function ready(data) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { start(data); });
    else start(data);
  }
  if (window.__WDJS_TEST) { window.__WDJS_TEST({ index: index, search: search }); }
  fetch(base + 'jobs.json').then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); }).then(ready).catch(function () {});
})();

/* Wednesdata home (www.wednesdata.com).
   The Ghost "Home" page holds one HTML card: <div id="wednesdata-home"> with the subscribe form inside it, and this
   script. Portal binds that form when the page loads, so the form has to be in the page from the start.
   This script loads home.html from the folder it was itself loaded from, moves the form into the hero, then fills
   the hero card (the issue named in CARD_ISSUE with its picture, or else the latest issue) and the list under it from /featured/rss/ (Featured posts whose primary tag is 뉴스레터, as set
   in routes.yaml). Only issues on work and pay are shown: everything sent from CAREER_FROM on, and the earlier
   issues named in CAREER_PAST. If home.html cannot be loaded, a short fallback with the form and two links is
   shown instead; if the feed cannot be read, the issues written in home.html stay. */
(function () {
  var root = document.getElementById('wednesdata-home');
  if (!root) return;

  // The newsletter narrowed to work and pay with the 2026-12-23 issue (sent 06:00 KST, 21:00 UTC the day before)
  var CAREER_FROM = Date.UTC(2026, 11, 22, 0, 0);
  var CAREER_PAST = ['eaps-2025-resting-youth', 'input-output-tables-2024', 'education-at-a-glance-2026',
    'establishment-labor-survey-2026-08', 'ai-regional-labor-market-2026'];

  // The issue that stays on the hero card, by the day it was sent (Korean time). Its picture is hero/<that day>.png.
  // To put another issue there, add its picture to hero/ and change this date.
  var CARD_ISSUE = '2026-12-23';

  var me = document.currentScript;
  var base = me && me.src ? me.src.replace(/[^\/]*$/, '') : 'https://yehwanhwang.github.io/wednesdata/home/';
  var form = root.querySelector('form[data-members-form]');
  var fallback =
    '<section class="wd-hero"><div class="wd-in">' +
    '<p class="wd-eyebrow">통계로 읽는 커리어 트렌드</p>' +
    '<div class="wd-signup" data-signup></div>' +
    '<p class="wd-fallback"><a href="/blog/">전체 글 보기</a> · <a href="/contact-us/">협업 문의</a></p>' +
    '</div></section>';

  if (!window.fetch) { show(fallback); return; }

  fetch(base + 'home.html', { cache: 'no-cache' })
    .then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
    .then(function (html) { show(html); fillIssues(); })
    .catch(function () { show(fallback); });

  function show(html) {
    // Setting innerHTML detaches the form, but the element (and Portal's listener on it) is kept in `form`
    root.innerHTML = html;
    var slot = root.querySelector('[data-signup]');
    if (form) (slot || root).appendChild(form);
    root.setAttribute('data-ready', '');
    if (location.hash && location.hash.indexOf('#/') !== 0) {
      var target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (target) target.scrollIntoView();
    }
  }

  function fillIssues() {
    if (!window.DOMParser) return;
    fetch('/featured/rss/')
      .then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
      .then(function (text) {
        var xml = new DOMParser().parseFromString(text, 'text/xml');
        var items = Array.prototype.slice.call(xml.getElementsByTagName('item')).map(read).filter(onCareer);
        if (!items.length) return;
        // The card shows the issue named in CARD_ISSUE with its picture; newer issues then head the list.
        // Before that issue is out (or once it has left the feed) the card shows the latest issue without a picture.
        var card = items.filter(function (it) { return dayKey(it.date) === CARD_ISSUE; })[0];
        var shown = card || items[0];
        var rest = items.filter(function (it) { return it !== shown; });
        fillLatest(root.querySelector('[data-latest]'), shown, !!card);
        if (rest.length) fillList(root.querySelector('[data-issues]'), rest);
      })
      .catch(function () {});
  }

  function onCareer(it) {
    if (!it) return false;
    if (it.date && it.date.getTime() >= CAREER_FROM) return true;
    var slug = it.href.replace(/[?#].*$/, '').replace(/\/$/, '').split('/').pop();
    return CAREER_PAST.indexOf(slug) !== -1;
  }

  // One RSS item: titles are "문장형 제목: 공식 데이터명", so the part after the last ": " becomes the data name
  function read(item) {
    var link = childText(item, 'link');
    var title = childText(item, 'title');
    if (!link || !title) return null;
    var cut = title.lastIndexOf(': ');
    var date = new Date(childText(item, 'pubDate'));
    return {
      href: link,
      title: cut > 0 ? title.slice(0, cut) : title,
      data: cut > 0 ? title.slice(cut + 2) : '',
      fact: fact(childText(item, 'description')),
      date: isNaN(date.getTime()) ? null : date
    };
  }

  // The excerpt (RSS description) is written as "the number. what it counts.", so a short first sentence is shown
  // large and the rest under it. Older issues without such an excerpt (too long, or a bullet list) show none.
  function fact(text) {
    text = (text || '').replace(/\s+/g, ' ').trim();
    if (!text || text.length > 110 || text.charAt(0) === '*') return null;
    var m = text.match(/^(.{2,18}?)\.\s+(.+)$/);
    return m ? { num: m[1], text: m[2], whole: text } : { num: '', text: text, whole: text };
  }

  function fillLatest(box, it, withPicture) {
    if (!box) return;
    box.href = it.href;
    var num = box.querySelector('.wd-fact-num');
    var hasNum = !!(it.fact && it.fact.num);
    setText(num, hasNum ? it.fact.num : it.title);
    if (num) num.className = 'wd-fact-num' + (hasNum ? '' : ' wd-fact-plain');
    setText(box.querySelector('.wd-fact-text'), it.fact ? it.fact.text : '');
    setText(box.querySelector('.wd-fact-title'), hasNum ? it.title : '');
    setText(box.querySelector('.wd-fact-data'), it.data);
    var pen = box.querySelector('.wd-pen');
    var day = it.date && kst(it.date);
    if (withPicture) picture(box, it);
    if (pen && day) {
      pen.innerHTML = '';
      var d = document.createElement('span');
      d.className = 'wd-pen-date';
      d.textContent = day.month + '월 ' + day.day + '일';
      pen.appendChild(d);
      pen.appendChild(document.createTextNode(' ' + day.weekday + '에 보낸 메일'));
    }
  }

  // The picture of the issue on the card takes the place of the large number and its sentence.
  // If the file cannot be loaded, they stay.
  function picture(box, it) {
    var img = new Image();
    img.className = 'wd-fact-img';
    img.alt = it.fact ? it.fact.whole : it.title;
    img.onload = function () {
      var num = box.querySelector('.wd-fact-num');
      if (!num || !num.parentNode) return;
      num.parentNode.insertBefore(img, num);
      setText(box.querySelector('.wd-fact-title'), it.title);
      box.className += ' wd-fact-pic';
    };
    img.src = base + 'hero/' + CARD_ISSUE + '.png';
  }

  // "2026-12-23" for a date, in Korean time
  function dayKey(date) {
    var day = date && kst(date);
    return day && day.year ? day.year + '-' + ('0' + day.month).slice(-2) + '-' + ('0' + day.day).slice(-2) : '';
  }

  function fillList(box, items) {
    if (!box) return;
    var rows = items.slice(0, 5).map(row);
    box.innerHTML = '';
    rows.forEach(function (r) { box.appendChild(r); });
  }

  function row(it) {
    var li = document.createElement('li');
    var a = document.createElement('a');
    a.className = 'wd-row';
    a.href = it.href;
    var day = it.date && kst(it.date);
    var now = kst(new Date());
    a.appendChild(span('wd-row-date', day ? (now && day.year !== now.year ? day.year + '년 ' : '') + day.month + '월 ' + day.day + '일' : ''));
    var main = span('wd-row-main', '');
    main.appendChild(span('wd-row-title', it.title));
    if (it.fact) main.appendChild(span('wd-row-fact', it.fact.whole));
    a.appendChild(main);
    a.appendChild(span('wd-row-data', it.data));
    li.appendChild(a);
    return li;
  }

  // Year, month, day and weekday of a date in Korean time (posts go out at 06:00 KST, 21:00 UTC the day before)
  function kst(date) {
    var out = {};
    try {
      new Intl.DateTimeFormat('ko-KR', { timeZone: 'Asia/Seoul', year: 'numeric', month: 'numeric', day: 'numeric', weekday: 'long' })
        .formatToParts(date)
        .forEach(function (p) { out[p.type] = p.value; });
    } catch (e) { return null; }
    return out.month && out.day ? out : null;
  }

  function childText(item, tag) {
    var el = item.getElementsByTagName(tag)[0];
    return el ? el.textContent.trim() : '';
  }

  function span(cls, text) {
    var s = document.createElement('span');
    s.className = cls;
    s.textContent = text;
    return s;
  }

  function setText(el, text) {
    if (el) el.textContent = text;
  }
})();

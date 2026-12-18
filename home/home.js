/* Wednesdata home (www.wednesdata.com).
   The Ghost "Home" page holds one HTML card: <div id="wednesdata-home"> with the subscribe form inside it, and this
   script. Portal binds that form when the page loads, so the form has to be in the page from the start.
   This script loads home.html from the folder it was itself loaded from, moves the form into the hero and points the
   pictures in home.html at this folder. Everything else in home.html is fixed text; nothing is read from the feed.
   If home.html cannot be loaded, a short fallback with the form and two links is shown instead. */
(function () {
  var root = document.getElementById('wednesdata-home');
  if (!root) return;

  var me = document.currentScript;
  var base = me && me.src ? me.src.replace(/[^\/]*$/, '') : 'https://yehwanhwang.github.io/wednesdata/home/';
  var form = root.querySelector('form[data-members-form]');
  var fallback =
    '<section class="wd-hero"><div class="wd-in">' +
    '<p class="wd-eyebrow">통계로 읽는 커리어 트렌드</p>' +
    '<div class="wd-signup" data-signup></div>' +
    '<p class="wd-fallback"><a href="/blog/">전체 글 보기</a> · <a href="/contact-us/">광고 문의</a></p>' +
    '</div></section>';

  if (!window.fetch) { show(fallback); return; }

  fetch(base + 'home.html', { cache: 'no-cache' })
    .then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
    .then(function (html) { show(html); })
    .catch(function () { show(fallback); });

  function show(html) {
    // Setting innerHTML detaches the form, but the element (and Portal's listener on it) is kept in `form`
    root.innerHTML = html;
    var slot = root.querySelector('[data-signup]');
    if (form) (slot || root).appendChild(form);
    // Pictures in home.html are named relative to this folder
    Array.prototype.forEach.call(root.querySelectorAll('img[data-src]'), function (img) {
      img.src = base + img.getAttribute('data-src');
    });
    root.setAttribute('data-ready', '');
    if (location.hash && location.hash.indexOf('#/') !== 0) {
      var target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (target) target.scrollIntoView();
    }
  }
})();

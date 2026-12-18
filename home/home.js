/* Wednesdata home, about and ad enquiry pages (www.wednesdata.com).
   Each Ghost page holds one HTML card: <div id="wednesdata-home"> with its form inside it, and this script.
   data-page on the div names the file to load (home, about or contact; home when absent).
   Portal binds the subscribe form when the page loads, so that form has to be in the page from the start; the
   enquiry form on the contact page sits in the card too, so its wording can be changed in Ghost.
   This script loads {page}.html from the folder it was itself loaded from, moves the subscribe form into
   [data-signup] and any other form into [data-form], and points the pictures at this folder. Everything else is
   fixed text; nothing is read from the feed. If the file cannot be loaded, a short fallback with the forms is shown. */
(function () {
  var root = document.getElementById('wednesdata-home');
  if (!root) return;

  var me = document.currentScript;
  var base = me && me.src ? me.src.replace(/[^\/]*$/, '') : 'https://yehwanhwang.github.io/wednesdata/home/';
  var page = root.getAttribute('data-page') || 'home';
  if (!/^[a-z-]+$/.test(page)) page = 'home';
  var form = root.querySelector('form[data-members-form]');
  var otherForms = Array.prototype.slice.call(root.querySelectorAll('form:not([data-members-form])'));
  var fallback =
    '<section class="wd-hero"><div class="wd-in">' +
    '<p class="wd-eyebrow">통계로 읽는 커리어 트렌드</p>' +
    '<div class="wd-signup" data-signup></div><div data-form></div>' +
    '<p class="wd-fallback"><a href="/blog/">전체 글 보기</a> · <a href="/contact-us/">광고 문의</a></p>' +
    '</div></section>';

  if (!window.fetch) { show(fallback); return; }

  fetch(base + page + '.html', { cache: 'no-cache' })
    .then(function (r) { return r.ok ? r.text() : Promise.reject(r.status); })
    .then(function (html) { show(html); })
    .catch(function () { show(fallback); });

  function show(html) {
    // Setting innerHTML detaches the form, but the element (and Portal's listener on it) is kept in `form`
    root.innerHTML = html;
    var slot = root.querySelector('[data-signup]');
    if (form) (slot || root).appendChild(form);
    var formSlot = root.querySelector('[data-form]');
    otherForms.forEach(function (f) { (formSlot || root).appendChild(f); });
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

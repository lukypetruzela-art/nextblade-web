/* NextBlade website behaviour: navigation, reveal, Momentum and Journey entrances .
   No dependencies. Everything works without JavaScript; JS only adds motion . */
(function () {
  'use strict';

  var CONTACT_EMAIL = 'hello@nextblade.app';

  var CS = (document.documentElement.lang || 'en').indexOf('cs') === 0;
  var T = function (en, cs) { return CS ? cs : en; };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- Phone illustrations show today's date and a greeting for the time of day (same rules as the app)
  (function () {
    var now = new Date();
    var loc = CS ? 'cs-CZ' : 'en-GB';
    var m = now.getHours() * 60 + now.getMinutes();
    var part = (m >= 240 && m < 720) ? 0 : (m >= 720 && m < 1080) ? 1 : 2;
    var greet = CS ? ['Dobré ráno', 'Dobré odpoledne', 'Dobrý večer'][part] : ['Good morning', 'Good afternoon', 'Good evening'][part];
    var long = CS
      ? now.toLocaleDateString(loc, { weekday: 'long', day: 'numeric', month: 'long' })
      : now.toLocaleDateString(loc, { weekday: 'long', day: 'numeric', month: 'long' }).replace(/^(\w+) /, '$1, ');
    var short = CS ? now.getDate() + '. ' + (now.getMonth() + 1) + '. ' + now.getFullYear()
      : now.toLocaleDateString(loc, { day: 'numeric', month: 'short', year: 'numeric' });
    document.querySelectorAll('[data-greet]').forEach(function (el) { el.textContent = greet; });
    document.querySelectorAll('[data-today]').forEach(function (el) { el.textContent = long; });
    document.querySelectorAll('[data-today-short]').forEach(function (el) { el.textContent = short; });
  })();

  // ---- Header + mobile navigation -----------------------------------------
  var header = document.getElementById('header');
  var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  var menuBtn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  var mq = window.matchMedia('(max-width: 899px)');
  function setMenu(open) {
    nav.classList.toggle('open', open);
    document.body.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? T('Close menu', 'Zavřít menu') : T('Open menu', 'Otevřít menu'));
    if (mq.matches) { if (open) nav.removeAttribute('inert'); else nav.setAttribute('inert', ''); }
  }
  function syncInert() { if (mq.matches && !nav.classList.contains('open')) nav.setAttribute('inert', ''); else nav.removeAttribute('inert'); }
  syncInert(); (mq.addEventListener ? mq.addEventListener('change', syncInert) : mq.addListener(syncInert));
  menuBtn.addEventListener('click', function () {
    var open = menuBtn.getAttribute('aria-expanded') !== 'true';
    setMenu(open);
    if (open) { var first = nav.querySelector('a'); if (first) first.focus(); }
  });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); menuBtn.focus(); }
  });

  // ---- Entrances (reveal, Momentum grid, Journey map) -----------------------
  var targets = document.querySelectorAll('.reveal, .mgrid, .jmap');
  if (!reduce && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -10% 0px', threshold: 0.12 });
    targets.forEach(function (el) { io.observe(el); });
  } else {
    targets.forEach(function (el) { el.classList.add('in'); });
  }

  // ---- Day-cycle index: highlight the stage in view ------------------------
  var stages = Array.prototype.slice.call(document.querySelectorAll('.stage'));
  var links = Array.prototype.slice.call(document.querySelectorAll('.cycle-index a'));
  var bar = document.querySelector('.cycle-index .progress');
  if (stages.length && 'IntersectionObserver' in window) {
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var i = stages.indexOf(en.target);
        links.forEach(function (a, j) { if (j === i) a.setAttribute('aria-current', 'step'); else a.removeAttribute('aria-current'); });
        if (bar) bar.style.width = ((i + 1) / stages.length * 100) + '%';
      });
    }, { rootMargin: '-45% 0px -45% 0px' });
    stages.forEach(function (s) { so.observe(s); });
  }
})();

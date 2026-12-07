/* NextBlade website behaviour: navigation, reveal, Momentum and Journey entrances, beta form.
   No dependencies. Everything works without JavaScript; JS only adds motion and the form submit. */
(function () {
  'use strict';

  var FORM_ENDPOINT = 'https://formspree.io/f/mppdoaaq';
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

  // ---- Beta form -----------------------------------------------------------
  var form = document.getElementById('beta-form');
  if (!form) return;
  var ICON = form.querySelector('#beta-submit svg');
  var submitBtn = document.getElementById('beta-submit');
  var statusEl = document.getElementById('form-status');
  var MSG = CS ? {
    required: 'Vyplňte prosím toto pole.',
    select: 'Vyberte prosím jednu možnost.',
    email: 'Zadejte prosím platnou e-mailovou adresu.',
    consent: 'Potvrďte prosím souhlas, abychom vás mohli kontaktovat ohledně bety.',
    sending: 'Odesílám…',
    submit: 'Požádat o pozvánku',
    ok: 'Děkujeme! Jste na seznamu. Až bude vaše pozvánka připravená, napíšeme vám.',
    dup: 'Z tohoto prohlížeče už jste o pozvánku požádali. Děkujeme!',
    mailto: 'Otevřeli jsme vám e-mail s vyplněnými údaji, stačí ho odeslat. Pokud se nic neotevřelo, napište nám na ' + CONTACT_EMAIL + '.',
    fail: 'Něco se nepovedlo a žádost se neodeslala. Zkuste to prosím znovu, nebo nám napište na ' + CONTACT_EMAIL + '.',
    subject: 'Žádost o betu NextBlade'
  } : {
    required: 'Please fill in this field.',
    select: 'Please choose an option.',
    email: 'Please enter a valid email address.',
    consent: 'Please confirm so we can contact you about the beta.',
    sending: 'Sending…',
    submit: 'Request an invite',
    ok: 'Thank you! You’re on the list. We’ll email you when your invitation is ready.',
    dup: 'You’ve already requested an invite from this browser. Thank you!',
    mailto: 'We’ve opened your email app with your details filled in. Just press send. If nothing opened, email us at ' + CONTACT_EMAIL + '.',
    fail: 'Something went wrong and your request was not sent. Please try again, or email us at ' + CONTACT_EMAIL + '.',
    subject: 'NextBlade beta request'
  };

  function showStatus(kind, text) {
    statusEl.className = 'form-status show ' + kind;
    statusEl.textContent = text;
  }
  function setError(input, text) {
    var err = document.getElementById(input.getAttribute('aria-describedby'));
    input.setAttribute('aria-invalid', text ? 'true' : 'false');
    if (err) err.textContent = text || '';
  }
  function validate() {
    var firstBad = null;
    form.querySelectorAll('[required]').forEach(function (el) {
      var msg = '';
      if (el.type === 'checkbox') { if (!el.checked) msg = MSG.consent; }
      else if (!el.value.trim()) msg = el.tagName === 'SELECT' ? MSG.select : MSG.required;
      else if (el.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(el.value.trim())) msg = MSG.email;
      setError(el, msg);
      if (msg && !firstBad) firstBad = el;
    });
    if (firstBad) firstBad.focus();
    return !firstBad;
  }
  form.querySelectorAll('[required]').forEach(function (el) {
    el.addEventListener(el.type === 'checkbox' || el.tagName === 'SELECT' ? 'change' : 'blur', function () {
      if (el.getAttribute('aria-invalid') === 'true') validate();
    });
  });

  function alreadySent(email) {
    try { return localStorage.getItem('nb-beta') === email.toLowerCase(); } catch (e) { return false; }
  }
  function remember(email) {
    try { localStorage.setItem('nb-beta', email.toLowerCase()); } catch (e) { /* storage unavailable */ }
  }

  var busy = false;
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    if (form._gotcha && form._gotcha.value) return; // bot
    if (!validate()) return;

    var data = new FormData(form);
    data.append('language', CS ? 'cs' : 'en');
    var email = String(data.get('email')).trim();
    if (alreadySent(email)) { showStatus('ok', MSG.dup); return; }

    if (!FORM_ENDPOINT) {
      var lines = ['name', 'email', 'specialty', 'career_stage', 'country', 'feedback'].map(function (k) { return k + ': ' + (data.get(k) || ''); });
      lines.push('language: ' + (CS ? 'cs' : 'en'));
      lines.push('product news: ' + (data.get('marketing_consent') ? 'yes' : 'no'));
      showStatus('info', MSG.mailto);
      var a = document.createElement('a');
      a.href = 'mailto:' + CONTACT_EMAIL + '?subject=' + encodeURIComponent(MSG.subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      a.rel = 'noopener'; document.body.appendChild(a); a.click(); a.remove();
      return;
    }

    busy = true; submitBtn.disabled = true; submitBtn.textContent = MSG.sending;
    fetch(FORM_ENDPOINT, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        remember(email); form.reset(); showStatus('ok', MSG.ok);
      })
      .catch(function () { showStatus('error', MSG.fail); })
      .then(function () { busy = false; submitBtn.disabled = false; submitBtn.textContent = MSG.submit; if (ICON) submitBtn.appendChild(ICON); });
  });
})();

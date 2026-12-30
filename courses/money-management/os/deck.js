/* Money Management slide engine (Homeplace design).
 * One slide shows at a time. Next reveals the next part of a slide, then moves to the next slide.
 * Nothing moves by itself. Keys: arrows, Page Up/Down, Space, Home, End, number + Enter,
 * N notes, F full screen, B black screen, Z enlarge picture, O all slides, Escape closes. */
(function (global) {
  'use strict';
  var doc = document, deck = doc.querySelector('.deck');
  if (!deck) return;
  var $ = function (q, el) { return (el || doc).querySelector(q); }, $$ = function (q, el) { return Array.from((el || doc).querySelectorAll(q)); };
  var slides = $$('.slide', deck), index = 0, typed = '', leaving = 0;
  var calm = matchMedia('(prefers-reduced-motion: reduce)'), small = matchMedia('(max-width: 800px)');
  var KEY = 'mmos:slide:' + location.pathname, WEEK = Number((/\/week-(\d+)\//.exec(location.pathname) || [])[1]) || 0;
  var jump = $('[data-jump]'), menu = $('.menu'), menuButton = $('[data-menu]'), notes = $('.notes-panel'), notesButton = $('[data-notes]');

  /* The place in the lesson lives in sessionStorage: a reload keeps it, a new browser window starts at slide 1. */
  function saved() { try { return parseInt(sessionStorage.getItem(KEY), 10); } catch (e) { return NaN; } }
  function save() {
    try { sessionStorage.setItem(KEY, String(index)); } catch (e) { /* storage blocked */ }
    if (WEEK && global.VubProgress) try { global.VubProgress.saveSlide('mm', WEEK, index, slides.length); } catch (e) { /* storage blocked */ }
  }
  /* progress.js reads localStorage as it loads, so it is only loaded when storage works. */
  function loadProgress() {
    if (!WEEK) return;
    try { localStorage.getItem('vub:progress:v1'); } catch (e) { return; }
    var s = doc.createElement('script'); s.src = '/shared/progress.js'; s.onload = save; doc.head.appendChild(s);
  }

  function parts(s) { return $$('.build', s); }
  function shown(s) { return Number(s.dataset.step || 0); }
  function setStep(s, n) {
    var list = parts(s); n = Math.max(list.length ? 1 : 0, Math.min(list.length, n));
    list.forEach(function (el, k) { el.classList.toggle('on', k < n); el.classList.toggle('now', k === n - 1); });
    s.dataset.step = String(n); buttons();
  }
  function buttons() {
    var s = slides[index];
    $('[data-prev]').disabled = index === 0 && shown(s) <= 1;
    $('[data-next]').disabled = index === slides.length - 1 && shown(s) >= parts(s).length;
  }

  /* Fit: pictures are drawn as large as the space allows, and words shrink a little only when a slide would overflow. */
  function height(el) { return 100 * el.getBoundingClientRect().height / deck.clientWidth; }
  function sizePicture(pic, wide, tall) {
    pic.style.setProperty('--z', 1);
    var z = Math.min(wide / 40, tall / height(pic.firstElementChild)); pic.style.setProperty('--z', z.toFixed(3));
    var over = height(pic.firstElementChild) / tall; if (over > 1) pic.style.setProperty('--z', (z / over - .004).toFixed(3)); // browsers round thin borders
  }
  function fit(s) {
    var panel = $('.panel', s), pic = $('.g-draw', s), f = 1;
    panel.style.removeProperty('--fit');
    if (small.matches) { if (pic) pic.style.removeProperty('--z'); return; }
    if (pic) {
      if (pic.classList.contains('big')) { sizePicture(pic, 88, 49.5); return; }
      var row = pic.parentNode; sizePicture(pic, 52, 100 * (panel.clientHeight - row.offsetTop) / deck.clientWidth - .4);
    }
    while (panel.scrollHeight > panel.clientHeight + 1 && f > .7) { f -= .02; panel.style.setProperty('--fit', f.toFixed(2)); }
  }

  function go(to, dir) {
    typed = ''; if (isOver()) overview(false); enlarge(false);
    to = Math.max(0, Math.min(slides.length - 1, to || 0));
    var old = slides[index], s = slides[to];
    deck.style.setProperty('--dir', dir === 'back' ? -1 : 1);
    clearTimeout(leaving); slides.forEach(function (x) { x.classList.remove('is-leaving'); });
    if (old !== s) {
      old.classList.remove('is-active'); old.setAttribute('aria-hidden', 'true'); old.inert = true;
      if (!calm.matches) { old.classList.add('is-leaving'); leaving = setTimeout(function () { old.classList.remove('is-leaving'); }, 200); }
    }
    index = to; s.classList.add('is-active'); s.removeAttribute('aria-hidden'); s.inert = false;
    deck.dataset.k = s.dataset.k;
    deck.style.setProperty('--p', slides.length > 1 ? index / (slides.length - 1) : 0);
    deck.style.setProperty('--done', (index + 1) / slides.length);
    $('.count').textContent = (index + 1) + ' of ' + slides.length;
    notes.innerHTML = $('.notes', s).innerHTML;
    var at = 0; Array.from(jump.options).forEach(function (o) { if (index >= Number(o.value)) at = o.value; }); jump.value = String(at);
    setStep(s, dir === 'back' ? parts(s).length : 1); fit(s); save();
    history.replaceState(null, '', location.pathname + location.search + '#' + (index + 1));
    doc.dispatchEvent(new CustomEvent('mm:slide', { detail: { index: index, slide: s } }));
  }
  function next() { var s = slides[index]; if (shown(s) < parts(s).length) setStep(s, shown(s) + 1); else if (index < slides.length - 1) go(index + 1); }
  function prev() { var s = slides[index]; if (shown(s) > 1) setStep(s, shown(s) - 1); else if (index > 0) go(index - 1, 'back'); }

  /* Enlarge the picture, growing from where it was. */
  function enlarge(on) {
    var s = slides[index], pic = $('.g-draw', s), button = $('.enl', s);
    if (!pic || small.matches) return;
    if (on === undefined) on = !pic.classList.contains('big');
    if (on === pic.classList.contains('big')) return;
    var a = pic.getBoundingClientRect(); pic.classList.toggle('big', on); fit(s); var b = pic.getBoundingClientRect();
    button.textContent = on ? 'Close picture' : 'Enlarge picture'; button.setAttribute('aria-pressed', String(on));
    if (!calm.matches) pic.animate([{ transformOrigin: '0 0', transform: 'translate(' + (a.left - b.left) + 'px,' + (a.top - b.top) + 'px) scale(' + a.width / b.width + ')' }, { transformOrigin: '0 0', transform: 'none' }], { duration: 380, easing: 'cubic-bezier(.2,.8,.2,1)' });
  }

  function isOver() { return deck.classList.contains('over'); }
  function overview(on) {
    if (on === undefined) on = !isOver();
    if (on === isOver()) return;
    openMenu(false); if (on) enlarge(false);
    deck.classList.toggle('over', on); $('[data-over]').setAttribute('aria-pressed', String(on));
    slides.forEach(function (s, k) {
      s.classList.toggle('here', on && k === index);
      $('.panel', s).inert = on; s.inert = !on && k !== index;
      if (on || k === index) s.removeAttribute('aria-hidden'); else s.setAttribute('aria-hidden', 'true');
    });
    if (on) { slides.forEach(function (s) { if ($('.g-draw', s) && !$('.g-draw', s).style.getPropertyValue('--z')) $('.g-draw', s).style.setProperty('--z', 1.2); }); $('.pick', slides[index]).focus({ preventScroll: true }); slides[index].scrollIntoView({ block: 'center' }); }
    else fit(slides[index]);
  }
  function openMenu(on) { menu.hidden = !on; menuButton.setAttribute('aria-expanded', String(on)); }
  function toggleNotes() { notes.hidden = !notes.hidden; notesButton.setAttribute('aria-expanded', String(!notes.hidden)); }
  function fullscreen() { if (doc.fullscreenElement) doc.exitFullscreen(); else if (doc.documentElement.requestFullscreen) doc.documentElement.requestFullscreen().catch(function () {}); }

  function onKey(e) {
    if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey) { typed = ''; return; }
    var t = e.target, k = e.key, low = k.toLowerCase();
    if (k === 'Escape') { if (!menu.hidden) { openMenu(false); menuButton.focus(); } else { enlarge(false); overview(false); } return; }
    if (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)) return;
    if (/^[0-9]$/.test(k)) { typed += k; return; }
    if (k === 'Enter' && typed) { e.preventDefault(); go(Number(typed) - 1); return; }
    typed = '';
    if (low === 'o') overview();
    else if (low === 'f') fullscreen();
    else if (low === 'b' || k === '.') doc.body.classList.toggle('blackout');
    else if (isOver()) return;
    else if (k === 'ArrowRight' || k === 'PageDown' || (k === ' ' && !t.closest('button,a'))) { e.preventDefault(); next(); }
    else if (k === 'ArrowLeft' || k === 'PageUp' || k === 'Backspace') { e.preventDefault(); prev(); }
    else if (k === 'Home') { e.preventDefault(); go(0); }
    else if (k === 'End') { e.preventDefault(); go(slides.length - 1); }
    else if (low === 'n') toggleNotes();
    else if (low === 'z') enlarge();
  }

  function checks() {
    $$('.mission-check').forEach(function (host) {
      var choices = $$('[data-choice]', host), status = $('[role="status"]', host), ask = status.textContent;
      function mark(picked) {
        choices.forEach(function (b) {
          var on = b === picked, right = on && b.dataset.choice === host.dataset.answer;
          b.setAttribute('aria-pressed', String(on)); b.classList.toggle('good', right);
          $('small', b).textContent = right ? 'Correct' : on ? 'Your answer' : '';
        });
        status.textContent = !picked ? ask : (picked.dataset.choice === host.dataset.answer ? 'Correct. ' : 'Reconsider. ') + host.dataset.why;
        fit(host.closest('.slide'));
      }
      choices.forEach(function (b) { b.addEventListener('click', function () { mark(b); }); });
      $('.check-reset', host).addEventListener('click', function () { mark(null); choices[0].focus(); });
    });
  }
  function fromHash() { var m = /^#(?:slide-|resume-\d+-)?(\d+)$/.exec(location.hash); return m && Number(m[1]) ? Number(m[1]) - 1 : null; }

  slides.forEach(function (s, k) {
    s.setAttribute('aria-hidden', 'true'); s.inert = true;
    var b = doc.createElement('button'); b.type = 'button'; b.className = 'pick'; b.setAttribute('aria-label', 'Slide ' + (k + 1) + ': ' + $('h1', s).textContent);
    b.addEventListener('click', function () { go(k); $('h1', slides[k]).focus({ preventScroll: true }); }); s.appendChild(b);
  });
  Array.from(jump.options).forEach(function (o) { var h = doc.createElement('h2'); h.className = 'sec'; h.textContent = o.textContent; slides[Number(o.value)].before(h); });
  $$('.enl').forEach(function (b) { b.addEventListener('click', function () { enlarge(); }); });
  [['next', next], ['prev', prev], ['over', overview], ['notes', toggleNotes], ['full', fullscreen]].forEach(function (x) { $('[data-' + x[0] + ']').addEventListener('click', function () { x[1](); }); });
  menuButton.addEventListener('click', function () { openMenu(menu.hidden); });
  doc.addEventListener('click', function (e) { if (!e.target.closest('.ctl')) openMenu(false); });
  jump.addEventListener('change', function () { go(Number(jump.value)); });
  doc.addEventListener('keydown', onKey);
  var x0 = null;
  deck.addEventListener('pointerdown', function (e) { x0 = e.pointerType === 'touch' && !isOver() ? e.clientX : null; });
  deck.addEventListener('pointerup', function (e) { if (x0 === null) return; var dx = e.clientX - x0; x0 = null; if (dx < -60) next(); else if (dx > 60) prev(); });
  addEventListener('hashchange', function () { var n = fromHash(); if (n !== null) go(n); });
  var refit = function () { if (!isOver()) fit(slides[index]); };
  addEventListener('resize', refit); new MutationObserver(refit).observe(doc.documentElement, { attributes: true, attributeFilter: ['data-text-size'] });
  if (doc.fonts) doc.fonts.ready.then(refit);
  checks();
  var start = fromHash(); if (start === null) start = saved(); go(isNaN(start) ? 0 : start); loadProgress();

  global.MMDeck = { go: go, next: next, prev: prev, reveal: function () { setStep(slides[index], 99); }, enlarge: enlarge, overview: overview, index: function () { return index; }, count: function () { return slides.length; } };
})(window);

/* Practice form: shows one section at a time. Saves nothing and sends nothing. */
(function () {
  'use strict';
  const parts = [...document.querySelectorAll('.part')];
  const back = document.querySelector('[data-back]');
  const next = document.querySelector('[data-next]');
  const jump = document.getElementById('jump');
  const tally = document.querySelector('.tally');
  let at = 0;

  function clear() {
    document.querySelectorAll('input,textarea').forEach(box => {
      if (box.type === 'radio') box.checked = false;
      else box.value = '';
    });
  }

  function count() {
    const boxes = [...document.querySelectorAll('[data-fill="1"]')].filter(b => !b.value.trim()).length;
    const picks = [...document.querySelectorAll('[data-choice]')].filter(f => !f.querySelector(':checked')).length;
    const left = boxes + picks;
    tally.textContent = left === 0 ? 'Every practice box is filled in.' : left + (left === 1 ? ' practice box is' : ' practice boxes are') + ' still empty. That is fine for practice.';
  }

  function show(i, focus) {
    at = Math.max(0, Math.min(parts.length - 1, i));
    parts.forEach((p, k) => { p.hidden = k !== at; });
    back.disabled = at === 0;
    next.hidden = at === parts.length - 1;
    jump.value = String(at + 1);
    if (at === parts.length - 1) count();
    if (focus) {
      parts[at].querySelector('h2').focus({ preventScroll: true });
      window.scrollTo(0, Math.max(0, document.querySelector('.jump').getBoundingClientRect().top + window.scrollY - 70));
    }
  }

  document.documentElement.classList.add('js');
  clear();
  show(0, false);
  back.addEventListener('click', () => show(at - 1, true));
  next.addEventListener('click', () => show(at + 1, true));
  jump.addEventListener('change', () => show(Number(jump.value) - 1, true));
  document.querySelector('[data-restart]').addEventListener('click', () => { clear(); show(0, true); });
  document.querySelector('[data-print]').addEventListener('click', () => window.print());
  /* Print every section, then go back to one at a time. */
  window.addEventListener('beforeprint', () => { count(); parts.forEach(p => { p.hidden = false; }); });
  window.addEventListener('afterprint', () => show(at, false));
  /* The Back button must not bring old answers with it. */
  window.addEventListener('pageshow', event => { if (event.persisted) { clear(); show(0, false); } });
})();

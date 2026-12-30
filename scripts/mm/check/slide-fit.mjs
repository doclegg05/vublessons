// Check every Money Management slide: nothing overflows the panel, no text under 24px, no drawing text clipped.
// Usage: node scripts/mm/check/slide-fit.mjs [--shots <dir>] [--week n] [--width 1366|1920] [--size lg]
// Weeks and widths are independent, so run several at once to save time.
import { chromium } from '@playwright/test';
import fs from 'node:fs';
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i < 0 ? d : args[i + 1]; };
const base = 'http://course.test';
const TYPES = { html: 'text/html', css: 'text/css', js: 'text/javascript', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', woff2: 'font/woff2', json: 'application/json' };
const shots = opt('--shots'); const only = opt('--week'); const size = opt('--size', ''); const width = opt('--width');
const browser = await chromium.launch(process.env.MM_SANDBOX ? { args: ['--single-process', '--no-zygote'] } : {});
const page = await browser.newPage({ reducedMotion: 'reduce' });
if (size) await page.addInitScript(s => localStorage.setItem('vub:textsize:v1', s), size);
page.setDefaultTimeout(10000);
// Pages come straight from disk, so a busy local server cannot drop a font and spoil the measurements.
await page.route('**/*', route => {
  const file = '.' + decodeURIComponent(new URL(route.request().url()).pathname);
  if (!fs.existsSync(file)) { console.log(`missing file ${file}`); process.exitCode = 1; return route.fulfill({ status: 404, body: '' }); }
  return route.fulfill({ body: fs.readFileSync(file), contentType: TYPES[file.split('.').pop()] || 'application/octet-stream' });
});
let bad = 0, total = 0;
for (const [w, h] of [[1366, 768], [1920, 1080]]) {
  if (width && String(w) !== width) continue;
  await page.setViewportSize({ width: w, height: h });
  for (let n = 1; n <= 6; n++) {
    if (only && String(n) !== only) continue;
    if (!fs.existsSync(`courses/money-management/weeks/week-0${n}/presentation.html`)) continue;
    await page.goto(`${base}/courses/money-management/weeks/week-0${n}/presentation.html`);
    await page.waitForFunction(() => window.MMDeck);
    const lost = await page.evaluate(async () => { await Promise.all([...document.fonts].map(f => f.load().catch(() => {}))); await document.fonts.ready; return [...document.fonts].filter(f => f.status !== 'loaded').map(f => f.family); });
    if (lost.length) throw new Error(`fonts did not load: ${lost}`);
    const count = await page.evaluate(() => MMDeck.count());
    for (let i = 0; i < count; i++) {
      await page.evaluate(k => { MMDeck.go(k); MMDeck.reveal(); }, i);
      total++;
      const found = await page.evaluate(() => {
        const s = [...document.querySelectorAll('.slide')].find(x => x.getBoundingClientRect().width && getComputedStyle(x).visibility !== 'hidden' && !x.hidden);
        const p = s.querySelector('.panel'), box = p.getBoundingClientRect(), out = [];
        if (p.scrollHeight > p.clientHeight + 2) out.push(`panel overflows by ${p.scrollHeight - p.clientHeight}px`);
        for (const el of p.querySelectorAll('*')) {
          const own = [...el.childNodes].some(c => c.nodeType === 3 && c.textContent.trim());
          if (!own || el.closest('.visually-hidden')) continue;
          const r = el.getBoundingClientRect(), f = parseFloat(getComputedStyle(el).fontSize), t = el.textContent.trim().slice(0, 40);
          if (!r.width) continue;
          if (!el.closest('.enl') && (r.top < box.top - 1 || r.left < box.left - 1)) out.push(`outside panel: "${t}"`);
          if (r.bottom > box.bottom + 1 || r.right > box.right + 1) out.push(`outside panel: "${t}"`);
          const inUi = el.closest('.ui');
          if (!inUi && f < 24 && !el.closest('.hud') && !el.closest('.app-badge') && !el.closest('.enl') && !el.closest('small')) out.push(`small text ${f}px: "${t}"`);
          if (inUi && !el.closest('.u-spill') && el.scrollWidth > el.clientWidth + 2 && el.clientWidth && getComputedStyle(el).overflow !== 'visible') out.push(`clipped in drawing: "${t}"`);
        }
        for (const b of p.querySelectorAll('.ui .u-t, .ui .u-bd, .ui .u-win, .ui tr')) {
          const clip = b.closest('.ui').getBoundingClientRect(), r = b.getBoundingClientRect();
          if (r.height && (r.bottom > clip.bottom + 2 || r.right > clip.right + 2)) out.push(`cut off in drawing: "${b.textContent.trim().slice(0, 30)}" by ${Math.round(Math.max(r.bottom - clip.bottom, r.right - clip.right))}px`);
        }
        const d = p.querySelector('.ui'); if (d) { const r = d.getBoundingClientRect(); if (r.bottom > box.bottom) out.push('drawing below panel'); }
        const fit = getComputedStyle(p).getPropertyValue('--fit'); if (fit && fit * getComputedStyle(p).getPropertyValue('--ts') < .86) out.push(`words shrunk to ${fit}`);
        const kids = [...p.querySelectorAll(':scope > *')].map(x => [x, x.getBoundingClientRect()]).filter(x => x[1].height);
        for (const [x, a] of kids) for (const [y, b] of kids) if (x !== y && a.top < b.top && a.bottom > b.top + 2 && a.right > b.left + 2 && b.right > a.left + 2 && !x.matches('.hud')) out.push(`${x.className || x.tagName} covers ${y.className || y.tagName}`);
        return { title: s.querySelector('h1').textContent, out: [...new Set(out)] };
      });
      if (found.out.length) { bad++; console.log(`${w} W${n} #${i + 1} ${found.title}: ${found.out.slice(0, 4).join(' | ')}`); }
      if (shots && w === 1366) await page.screenshot({ path: `${shots}/w${n}-${String(i + 1).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 60 });
    }
  }
}
await browser.close();
console.log(`${total} slides checked, ${bad} with problems`);
if (bad) process.exitCode = 1;

// Photograph the Money Management pages that are not slides, and check each one for sideways scrolling and small text.
// Usage: node scripts/mm/check/shot-pages.mjs --shots <dir> [--size lg] [--width 1366]
import { chromium } from '@playwright/test';
import fs from 'node:fs';
const args = process.argv.slice(2), opt = (k, d) => { const i = args.indexOf(k); return i < 0 ? d : args[i + 1]; };
const shots = opt('--shots'), size = opt('--size', ''), width = +opt('--width', 1366), root = 'courses/money-management/';
const TYPES = { html: 'text/html', css: 'text/css', js: 'text/javascript', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', json: 'application/json' };
const pages = ['index', 'syllabus', 'instructor-guide', 'weeks/week-07/index', 'weeks/week-07/run-sheet', 'handouts/compare-medical-forms', 'handouts/who-can-witness', 'handouts/where-to-get-this-signed', 'handouts/helpful-contacts', 'forms/financial-power-of-attorney', ...['pre', 'post'].flatMap(f => ['', '-printable', '-answer-key'].map(s => `assessments/${f}-test${s}`))];
const browser = await chromium.launch(process.env.MM_SANDBOX ? { args: ['--single-process', '--no-zygote'] } : {});
const page = await browser.newPage({ reducedMotion: 'reduce', viewport: { width, height: 900 } });
if (size) await page.addInitScript(s => localStorage.setItem('vub:textsize:v1', s), size);
await page.route('**/*', r => {
  let f = '.' + decodeURIComponent(new URL(r.request().url()).pathname); if (f.endsWith('/')) f += 'index.html';
  if (!fs.existsSync(f)) { console.log(`missing file ${f}`); process.exitCode = 1; return r.fulfill({ status: 404, body: '' }); }
  return r.fulfill({ body: fs.readFileSync(f), contentType: TYPES[f.split('.').pop()] || 'application/octet-stream' });
});
page.on('pageerror', e => { console.log('script error:', e.message); process.exitCode = 1; });
for (const p of pages) {
  await page.goto(`http://course.test/${root}${p}.html`); await page.evaluate(() => document.fonts.ready);
  const r = await page.evaluate(() => { const small = new Set(); for (const el of document.body.querySelectorAll('*')) { if ([...el.childNodes].some(c => c.nodeType === 3 && c.textContent.trim()) && el.getBoundingClientRect().width > 1 && parseFloat(getComputedStyle(el).fontSize) < 14.5) small.add(parseFloat(getComputedStyle(el).fontSize) + 'px ' + el.textContent.trim().slice(0, 40)); } return { wide: document.documentElement.scrollWidth - innerWidth, tall: document.documentElement.scrollHeight, small: [...small].slice(0, 4), h1: document.querySelectorAll('h1').length }; });
  console.log(p, JSON.stringify(r)); if (r.wide > 0) process.exitCode = 1;
  if (shots) await page.screenshot({ path: `${shots}/p-${p.replace(/\//g, '_')}.jpg`, type: 'jpeg', quality: 65, fullPage: true });
}
await browser.close();

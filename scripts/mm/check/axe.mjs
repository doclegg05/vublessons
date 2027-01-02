// Scan Money Management for WCAG A/AA problems: every page, and every slide of every deck.
// Usage: node scripts/mm/check/axe.mjs [--week n | --pages]   (no option: everything; weeks can run side by side)
import { chromium } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';
import fs from 'node:fs';
import path from 'node:path';
const args = process.argv.slice(2), week = args[args.indexOf('--week') + 1], root = 'courses/money-management';
const TYPES = { html: 'text/html', css: 'text/css', js: 'text/javascript', svg: 'image/svg+xml', png: 'image/png', json: 'application/json' };
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(f => f.isDirectory() ? walk(path.join(d, f.name)) : [path.join(d, f.name)]);
const all = walk(root).filter(f => f.endsWith('.html'));
const list = args.includes('--week') ? all.filter(f => f.includes(`week-0${week}/presentation`)) : args.includes('--pages') ? all.filter(f => !f.endsWith('presentation.html')) : all;
const browser = await chromium.launch(process.env.MM_SANDBOX ? { args: ['--single-process', '--no-zygote'] } : {});
const page = await (await browser.newContext({ reducedMotion: 'reduce', viewport: { width: 1366, height: 768 } })).newPage();
await page.route('**/*', r => { const f = '.' + decodeURIComponent(new URL(r.request().url()).pathname); return fs.existsSync(f) && fs.statSync(f).isFile() ? r.fulfill({ body: fs.readFileSync(f), contentType: TYPES[f.split('.').pop()] || 'application/octet-stream' }) : r.fulfill({ status: 404, body: '' }); });
let bad = 0, scans = 0;
async function scan(label) {
  scans++;
  const r = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).setLegacyMode().analyze();
  for (const v of r.violations) { bad++; console.log(`${label}: ${v.id} x${v.nodes.length}: ${v.nodes[0].html.slice(0, 140)} | ${(v.nodes[0].failureSummary || '').split('\n')[1] || ''}`.slice(0, 420)); }
}
for (const f of list) {
  await page.goto('http://course.test/' + f);
  if (!f.endsWith('presentation.html')) { await scan(f.replace(root + '/', '')); continue; }
  await page.waitForFunction(() => window.MMDeck);
  const n = await page.evaluate(() => MMDeck.count());
  for (let i = 0; i < n; i++) { await page.evaluate(k => { MMDeck.go(k); MMDeck.reveal(); }, i); await scan(`${f.slice(-28, -18)} slide ${i + 1}`); }
}
await browser.close();
console.log(`${args.join(' ') || 'all'}: ${scans} scanned, ${bad} problems`);
process.exitCode = bad ? 1 : 0;

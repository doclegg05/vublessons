// Money Management in the browser: tests, practice forms, shared computers and slides.
const { test, expect } = require('@playwright/test');
const base = '/courses/money-management';
const Items = require('../../courses/money-management/os/items.js');

async function take(page, form, pick) {
  await page.goto(`${base}/assessments/${form}-test.html`);
  await page.getByLabel('Your full name').fill('Sample Tester');
  await page.getByRole('button', { name: /^Start the/ }).click();
  for (const item of Items[form]) { await page.locator(`.opt[data-letter="${pick(item)}"]`).click(); await page.locator('[data-go="next"]').click(); }
  await page.locator('[data-go="submit"]').click(); await page.locator('[data-go="confirm"]').click();
}

for (const form of ['pre', 'post']) test(`the ${form}-test grades, sends once and makes a PDF`, async ({ page }) => {
  const sent = [];
  await page.route('**/*', r => { if (r.request().method() !== 'POST') return r.continue(); sent.push(new URLSearchParams(r.request().postData())); return r.fulfill({ status: 200, body: '' }); });
  const download = page.waitForEvent('download');
  await take(page, form, i => i.n === 1 ? (i.answer === 'A' ? 'B' : 'A') : i.answer);
  await expect(page.locator('.result-score')).toHaveText('19 of 20 correct');
  await expect(page.locator('.copy-status')).toContainText('submitted');
  expect((await download).suggestedFilename()).toMatch(/^MM-P(re|ost)Test-Tester-.*\.pdf$/);
  expect(sent.length).toBe(1);
  expect(sent[0].get('form-name')).toBe(`mm-${form}test`);
  expect(sent[0].get('record-id')).toMatch(new RegExp(`^MM-${form.toUpperCase()}-`));
  expect(await page.evaluate(() => JSON.parse(localStorage.getItem('mmos:outbox') || '[]').length)).toBe(0);
});

test('a test taken offline waits, survives Start fresh, and sends later', async ({ page }) => {
  let online = false, sent = 0;
  await page.route('**/*', r => { if (r.request().method() !== 'POST') return r.continue(); if (!online) return r.abort(); sent++; return r.fulfill({ status: 200, body: '' }); });
  await take(page, 'pre', i => i.answer);
  await expect(page.locator('.copy-status')).toContainText('Not sent yet');
  await page.evaluate(() => localStorage.setItem('dl2os:keep', '1'));
  await page.goto(`${base}/index.html`);
  await page.getByRole('button', { name: 'Start fresh on this computer' }).click();
  await expect(page.locator('[data-fresh-status]')).toContainText('waiting to send');
  expect(await page.evaluate(() => [JSON.parse(localStorage.getItem('mmos:outbox')).length, localStorage.getItem('dl2os:keep')])).toEqual([1, '1']);
  online = true;
  await page.goto(`${base}/assessments/post-test.html`);
  await expect.poll(() => page.evaluate(() => JSON.parse(localStorage.getItem('mmos:outbox')).length)).toBe(0);
  expect(sent).toBe(1);
});

for (const form of ['medical', 'financial']) test(`the ${form} practice form keeps and sends nothing`, async ({ page }) => {
  await page.goto(`${base}/practice/${form}-form.html`, { waitUntil: 'networkidle' });
  const requests = []; page.on('request', r => requests.push(r.url()));
  const box = page.locator('.part:not([hidden]) [data-fill="1"]').first();
  while (!await box.count()) await page.locator('[data-next]').click();
  await box.fill('Ruth Dawson');
  await page.locator('[data-next]').click();
  expect(requests).toEqual([]);
  expect(await page.evaluate(() => [Object.keys(localStorage).filter(k => !k.startsWith('vub:')).length, sessionStorage.length, document.cookie])).toEqual([0, 0, '']);
  await page.reload();
  expect(await page.locator('[data-fill="1"]').evaluateAll(all => all.filter(x => x.value).length)).toBe(0);
});

test('the homepage lists the course and each deck opens and moves by keyboard', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByText('Money Management').first()).toBeVisible();
  for (let n = 1; n <= 6; n++) {
    await page.goto(`${base}/weeks/week-0${n}/presentation.html`);
    await page.waitForFunction(() => window.MMDeck);
    const first = await page.locator('.slide:visible h1').first().textContent();
    await page.keyboard.press('ArrowRight');
    await expect.poll(() => page.locator('.slide:visible h1').first().textContent()).not.toBe(first);
  }
});

test('Start fresh clears worksheet typing and lesson places, and leaves other courses alone', async ({ page }) => {
  await page.goto(`${base}/weeks/week-03/worksheet.html`);
  await page.locator('textarea').first().fill('a private note');
  await page.evaluate(() => { sessionStorage.setItem('mmos:slide:x', '4'); localStorage.setItem('vub:progress:v1', JSON.stringify({ mm: { w1: 1 }, dl2: { w1: 2 }, _meta: { lastCourse: 'mm' } })); });
  await page.goto(`${base}/index.html`);
  await page.getByRole('button', { name: 'Start fresh on this computer' }).click();
  await expect(page.locator('[data-fresh-status]')).toContainText('ready for the next person');
  expect(await page.evaluate(() => [sessionStorage.length, JSON.parse(localStorage.getItem('vub:progress:v1'))])).toEqual([0, { dl2: { w1: 2 }, _meta: {} }]);
  await page.goto(`${base}/weeks/week-03/worksheet.html`);
  await expect(page.locator('textarea').first()).toHaveValue('');
});

test('slides show one action at a time, enlarge the picture, list every slide and keep the text size buttons', async ({ page }) => {
  await page.goto(`${base}/weeks/week-02/presentation.html#22`);
  await page.waitForFunction(() => window.MMDeck);
  const slide = page.locator('.slide.is-active');
  await expect(slide.locator('.build.on')).toHaveCount(1);
  await page.keyboard.press('ArrowRight');
  await expect(slide.locator('.build.on')).toHaveCount(2);
  await page.keyboard.press('z');
  await expect(slide.getByRole('button', { name: 'Close picture' })).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(slide.getByRole('button', { name: 'Enlarge picture' })).toBeVisible();
  await page.getByRole('button', { name: 'All slides' }).click();
  await page.getByRole('button', { name: /^Slide 24:/ }).click();
  await slide.locator('[data-choice="0"]').click();
  await expect(slide.locator('.mission-feedback')).toContainText('Correct.');
  await page.getByRole('button', { name: 'Menu' }).click();
  await page.getByRole('button', { name: 'Increase text size' }).click();
  await expect(page.locator('html')).toHaveAttribute('data-text-size', 'lg');
});

test('keyboard shortcuts such as Ctrl+C leave the chosen test answer alone', async ({ page }) => {
  await page.goto(`${base}/assessments/pre-test.html`);
  await page.getByLabel('Your full name').fill('Sample Tester');
  await page.getByRole('button', { name: /^Start the/ }).click();
  await page.keyboard.press('b');
  const chosen = () => page.locator('.opt').evaluateAll(all => all.map(o => o.outerHTML.replace(/ (tabindex|data-focus)="[^"]*"/g, '')).join());
  const before = await chosen();
  for (const key of ['Control+c', 'Control+a', 'Meta+c', 'Alt+d']) await page.keyboard.press(key);
  expect(await chosen()).toBe(before);
  await page.keyboard.press('c');
  expect(await chosen()).not.toBe(before);
});

test('the skip link moves focus into the lesson and stays on the same slide', async ({ page }) => {
  await page.goto(`${base}/weeks/week-02/presentation.html#20`);
  await page.waitForFunction(() => window.MMDeck);
  const title = page.locator('.slide.is-active h1, .slide.is-active h2').first();
  const before = await title.textContent();
  await page.locator('a.skip').focus();
  await page.keyboard.press('Enter');
  await page.waitForFunction(() => document.activeElement.closest('#main'));
  await page.waitForTimeout(300);
  expect(await title.textContent()).toBe(before);
  await page.reload();
  await page.waitForFunction(() => window.MMDeck);
  await expect(title).toHaveText(before);
});

for (const [week, form, after] of [[4, 'medical', 'Worksheet'], [5, 'financial', 'Starter file']]) test(`Week ${week}: the back arrow leaves the practice form, and the worksheet keeps its typing`, async ({ page }) => {
  await page.goto(`${base}/index.html`);
  const card = page.locator(`#week-${week}`);
  await card.getByRole('link', { name: 'Worksheet' }).click();
  await page.locator('textarea').first().fill('my three ways');
  await page.goBack();
  await card.getByRole('link', { name: 'Practice form' }).click();
  await expect(page).toHaveURL(new RegExp(`practice/${form}-form`));
  while (!await page.locator('.part:not([hidden]) [data-fill="1"]').count()) await page.locator('[data-next]').click();
  await page.locator('.part:not([hidden]) [data-fill="1"]').first().fill('Ruth Dawson');
  await page.getByRole('button', { name: 'Start over' }).click();
  await page.goBack();
  await expect(card.getByRole('link', { name: after })).toBeVisible();
  await page.goForward();
  await expect(page).toHaveURL(new RegExp(`practice/${form}-form`));
  expect(await page.locator('[data-fill="1"]').evaluateAll(all => all.filter(x => x.value).length)).toBe(0);
  await page.goBack();
  await card.getByRole('link', { name: 'Worksheet' }).click();
  await expect(page.locator('textarea').first()).toHaveValue('my three ways');
});

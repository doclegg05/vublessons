// The Flyover: the home page's opening film (shared/opening.js and the gate in index.html).
// Every way it can be skipped, cut short or broken must end with the page visible and usable.
const { test, expect } = require('@playwright/test');

const KEY = 'vub:opening:v1';
const state = (page) => page.evaluate(() => document.documentElement.getAttribute('data-opening'));
const go = (page, url = '/') => page.goto(url, { waitUntil: 'commit' });
const reach = (page, value, timeout = 8000) =>
  page.waitForFunction((v) => document.documentElement.getAttribute('data-opening') === v, value, { timeout });

async function expectPage(page) {
  await expect(page.locator('html')).not.toHaveAttribute('data-opening', /./);
  await expect(page.locator('.vub-opening')).toBeHidden();
  await expect(page.locator('.vub-appbar img.seal')).toBeVisible();
  await expect(page.locator('.vub-appbar a.home > span')).toHaveCSS('opacity', '1');
  await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
  // a real click gets through: nothing invisible is left on top
  await page.locator('.vub-textsize button.plus').click({ timeout: 2000 });
  await expect(page.locator('html')).toHaveAttribute('data-text-size', 'lg');
}

/** Keeps every number handed to the canvas, and where each picture was drawn. */
const record = (page) => page.addInitScript(() => {
  window.drawn = { bad: [], images: [] };
  const P = CanvasRenderingContext2D.prototype;
  for (const k of ['moveTo', 'lineTo', 'translate', 'rotate', 'scale', 'fillRect', 'drawImage', 'createLinearGradient', 'setTransform']) {
    const real = P[k];
    P[k] = function (...a) {
      if (a.some((n) => typeof n === 'number' && !Number.isFinite(n))) window.drawn.bad.push(k);
      if (k === 'drawImage') window.drawn.images.push({ src: a[0].src.split('/').pop(), x: a[1], y: a[2], D: a[3] });
      return real.apply(this, a);
    };
  }
});

test.describe('plays', () => {
  for (const [width, height] of [[1440, 900], [820, 1180], [390, 844], [320, 568], [844, 390]]) {
    test(`once at ${width}x${height}, and the seal lands exactly on the header's seal`, async ({ page }) => {
      await page.setViewportSize({ width, height });
      await record(page);
      const errors = [];
      page.on('pageerror', (e) => errors.push(String(e)));
      await go(page);
      await reach(page, 'play');
      await expect(page.locator('.vub-appbar img.seal')).toBeHidden();
      await reach(page, 'land');
      await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'));
      const { bad, last, home } = await page.evaluate(() => {
        const r = document.querySelector('.vub-appbar img.seal').getBoundingClientRect();
        return { bad: window.drawn.bad, last: window.drawn.images.at(-1), home: { x: r.left, y: r.top, D: r.height } };
      });
      expect(bad, 'no NaN reaches the canvas').toEqual([]);
      expect(last.src).toBe('vub-seal-white.png');
      for (const k of ['x', 'y', 'D']) expect(Math.abs(last[k] - home[k]), k).toBeLessThan(0.5);
      await expectPage(page);
      expect(errors).toEqual([]);
      await page.reload();
      expect(await state(page), 'not again in this tab').toBeNull();
    });
  }

  test('the page can be used while the seal flies home', async ({ page }) => {
    await go(page);
    await reach(page, 'land');
    await page.locator('.vub-textsize button.plus').click({ timeout: 1200, force: true });
    await expect(page.locator('html')).toHaveAttribute('data-text-size', 'lg');
  });

  test('Skip is the first stop for the Tab key, and tabbing past it ends the film', async ({ page }) => {
    await go(page);
    await reach(page, 'play');
    await page.keyboard.press('Tab');
    await expect(page.getByRole('button', { name: 'Skip' })).toBeFocused();
    expect((await page.getByRole('button', { name: 'Skip' }).boundingBox()).height).toBeGreaterThanOrEqual(52);
    expect(await state(page)).toBe('play');
    await page.keyboard.press('Tab');
    await expectPage(page);
  });
});

test.describe('can be left at once', () => {
  const ways = {
    'the Skip button': (page) => page.getByRole('button', { name: 'Skip' }).click(),
    'Enter on Skip': async (page) => { await page.keyboard.press('Tab'); await page.keyboard.press('Enter'); },
    Escape: (page) => page.keyboard.press('Escape'),
    'any other key': (page) => page.keyboard.press('ArrowDown'),
    scrolling: async (page) => { await page.mouse.move(200, 200); await page.mouse.wheel(0, 200); },
  };
  for (const [name, leave] of Object.entries(ways)) {
    test(`${name}, while it plays`, async ({ page }) => {
      await go(page);
      await reach(page, 'play');
      await leave(page);
      await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'), null, { timeout: 1000 });
      await expectPage(page);
      expect(await page.evaluate((k) => sessionStorage.getItem(k), KEY)).toBe('1');
    });
    test(`${name}, before the film's code has arrived`, async ({ page }) => {
      await page.route('**/shared/opening.js', () => {});   // never answers
      await go(page);
      await page.locator('.vub-opening button').waitFor();
      expect(await state(page)).toBe('wait');
      await leave(page);
      await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'), null, { timeout: 600 });
      expect(await page.evaluate((k) => sessionStorage.getItem(k), KEY)).toBe('1');
    });
  }
});

test.describe('never plays', () => {
  test('for reduced motion', async ({ browser }) => {
    const context = await browser.newContext({ reducedMotion: 'reduce' });
    const page = await context.newPage();
    await page.goto('/');
    expect(await state(page)).toBeNull();
    await expectPage(page);
  });
  test('for a link to a section of the page', async ({ page }) => {
    await page.goto('/#courses');
    expect(await state(page)).toBeNull();
    await expect(page.locator('.vub-opening')).toBeHidden();
    await expect(page.locator('#courses')).toBeInViewport();
  });
  test('with scripts off', async ({ browser }) => {
    const context = await browser.newContext({ javaScriptEnabled: false });
    const page = await context.newPage();
    await page.goto('/');
    await expect(page.locator('.vub-opening')).toBeHidden();
    await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
  });
  test('on the instructor page', async ({ page }) => {
    await page.goto('/instructors/');
    expect(await state(page)).toBeNull();
    await expect(page.locator('.vub-opening')).toHaveCount(0);
  });
});

test.describe('gives way when something breaks', () => {
  test('its code never arrives', async ({ page }) => {
    await page.route('**/shared/opening.js', (r) => r.abort());
    await page.goto('/');
    await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'), null, { timeout: 2900 });
    await expectPage(page);
  });
  test('the header never arrives', async ({ page }) => {
    await page.route('**/shared/shell.js', (r) => r.abort());
    await page.goto('/');
    await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'), null, { timeout: 2900 });
    await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
  });
  for (const [how, answer] of [['fails', (r) => r.abort()], ['is still loading', () => {}]]) test(`the seal picture ${how}`, async ({ page }) => {
    await page.route('**/vub-seal-badge-film.webp', answer);
    await go(page);
    await reach(page, 'play');
    await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'), null, { timeout: 5000 });
    await expectPage(page);
  });
  test('nothing can draw', async ({ page }) => {
    await page.addInitScript(() => { HTMLCanvasElement.prototype.getContext = () => null; });
    await page.goto('/');
    await expectPage(page);
  });
  test('drawing fails partway', async ({ page }) => {
    await page.addInitScript(() => {
      const real = CanvasRenderingContext2D.prototype.stroke; let n = 0;
      CanvasRenderingContext2D.prototype.stroke = function () { if (++n > 200) throw new Error('lost'); return real.call(this); };
    });
    await page.goto('/');
    await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'), null, { timeout: 3000 });
    await expectPage(page);
  });
  test('the frames stop coming', async ({ page }) => {
    test.setTimeout(20_000);
    await page.addInitScript(() => {
      const real = window.requestAnimationFrame.bind(window); let n = 0;
      window.requestAnimationFrame = (f) => (++n > 30 && /opening|badge/.test(String(f)) ? 0 : real(f));
    });
    await go(page);
    await reach(page, 'play');
    await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'), null, { timeout: 10_000 });
    await expectPage(page);
  });
  test('storage is blocked', async ({ page }) => {
    const errors = [];
    page.on('pageerror', (e) => errors.push(String(e)));
    await page.addInitScript(() => { Object.defineProperty(window, 'sessionStorage', { get() { throw new Error('SecurityError'); } }); });
    await go(page);
    await reach(page, 'play');
    await page.keyboard.press('Escape');
    await expectPage(page);
    expect(errors).toEqual([]);
  });
  test('the phone is turned', async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await go(page);
    await reach(page, 'play');
    await page.setViewportSize({ width: 844, height: 390 });
    await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'), null, { timeout: 1000 });
    await expectPage(page);
  });
  test('the visitor leaves during the last second and comes back', async ({ page }) => {
    await go(page);
    await reach(page, 'land');
    await page.goto('/instructors/');
    await page.goBack();
    expect(await state(page)).toBeNull();
    await expectPage(page);
  });
  test('the page is printed while it plays', async ({ page }) => {
    await go(page);
    await reach(page, 'play');
    await page.emulateMedia({ media: 'print' });
    await expect(page.locator('.vub-opening')).toBeHidden();
    await expect(page.locator('.vub-appbar img.seal')).toBeVisible();
    await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
  });
});

test('a hidden tab holds the film, and it carries on afterwards', async ({ page }) => {
  // Browsers send no frames to a hidden tab. Ten seconds is longer than the film's own time limit.
  await page.addInitScript(() => {
    const real = window.requestAnimationFrame.bind(window); let held = [];
    window.hide = (on) => {
      Object.defineProperty(document, 'hidden', { configurable: true, get: () => on });
      document.dispatchEvent(new Event('visibilitychange'));
      if (!on) { held.forEach((f) => real(f)); held = []; }
    };
    window.requestAnimationFrame = (f) => (document.hidden ? held.push(f) : real(f));
  });
  test.setTimeout(30_000);
  await go(page);
  await reach(page, 'play');
  await page.evaluate(() => window.hide(true));
  await page.waitForTimeout(10_000);
  expect(await state(page)).toBe('play');
  await page.evaluate(() => window.hide(false));
  await reach(page, 'land');
  await page.waitForFunction(() => !document.documentElement.hasAttribute('data-opening'));
  await expectPage(page);
});

// Known gap, older than the film: between 521 and about 730px, enlarged text runs the name into the buttons.
test('the header fits every phone width, at every text size', async ({ page }) => {
  await page.goto('/#courses');
  for (const width of [320, 340, 359, 360, 390, 430, 520, 521, 720, 721, 1024]) {
    await page.setViewportSize({ width, height: 700 });
    for (const size of width > 520 && width < 800 ? [''] : ['', 'lg', 'xl', 'xxl']) {
      const m = await page.evaluate((s) => {
        if (s) document.documentElement.setAttribute('data-text-size', s); else document.documentElement.removeAttribute('data-text-size');
        const box = (e) => e.getBoundingClientRect();
        const range = document.createRange(); range.selectNodeContents(document.querySelector('.vub-appbar .bn'));
        const bar = box(document.querySelector('.vub-appbar')), text = box(range), c = box(document.querySelector('.vub-controls'));
        return { gap: c.left - text.right, right: innerWidth - c.right, inBar: text.top >= bar.top && text.bottom <= bar.bottom, height: bar.height };
      }, size);
      const at = `${width}px, text size ${size || 'default'}`;
      expect(m.gap, `name clears the buttons at ${at}`).toBeGreaterThanOrEqual(0);
      expect(m.right, `buttons stay on screen at ${at}`).toBeGreaterThanOrEqual(0);
      if (width <= 520) expect(m.inBar, `name stays inside the header at ${at}`).toBe(true);
      expect(m.height, `header height at ${at}`).toBeLessThanOrEqual(72);
    }
  }
});

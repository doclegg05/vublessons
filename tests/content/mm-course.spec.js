// Money Management: the catalog, lessons, tests, forms and take-home files agree with each other.
const { test, expect } = require('@playwright/test');
const fs = require('node:fs');
const path = require('node:path');
const root = path.join(__dirname, '../..');
const dir = path.join(root, 'courses/money-management');
const read = p => fs.readFileSync(path.join(dir, p), 'utf8');
const Items = require('../../courses/money-management/os/items.js');
const course = require('../../courses.json').courses.find(c => c.id === 'money-management');
const text = html => html.replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ');
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(f => f.isDirectory() ? walk(path.join(d, f.name)) : [path.join(d, f.name)]);
const pages = walk(dir).filter(f => f.endsWith('.html'));

test('the course has six lessons and a test day', () => {
  expect(course.lessons.map(l => l.n)).toEqual([1, 2, 3, 4, 5, 6, 7]);
  expect(course.lessons[6].title).toBe('Test day');
  expect(fs.existsSync(path.join(dir, 'weeks/week-07/presentation.html'))).toBe(false);
  for (let n = 1; n <= 6; n++) for (const f of ['presentation', 'worksheet', 'lesson-plan', 'run-sheet', 'instructor-notes', 'answer-key']) expect(fs.existsSync(path.join(dir, `weeks/week-0${n}/${f}.html`)), `week ${n} ${f}`).toBe(true);
});

test('pre-test and post-test are parallel, and only cover Weeks 1 to 6', () => {
  const shape = f => Items[f].map(i => [i.n, i.week, i.domain, i.skill]);
  expect(shape('pre')).toEqual(shape('post'));
  const counts = {}; for (const i of Items.pre) counts[i.domain] = (counts[i.domain] || 0) + 1;
  expect(counts).toEqual({ track: 3, budget: 3, papers: 3, medical: 5, agent: 4, family: 2 });
  expect([...new Set(Items.pre.map(i => i.week))]).toEqual([1, 2, 3, 4, 5, 6]);
  for (const f of ['pre', 'post']) {
    const keys = {}; for (const i of Items[f]) { keys[i.answer] = (keys[i.answer] || 0) + 1; expect(new Set(i.options).size).toBe(4); }
    expect(keys).toEqual({ A: 5, B: 5, C: 5, D: 5 });
  }
  const syllabus = text(read('syllabus.html'));
  for (const d of Items.domains) expect(syllabus).toContain(`${d.name} ${counts[d.id]}`);
});

test('only instructor pages link to the instructor guide or an answer key', () => {
  const staff = /(instructor-guide|instructor-notes|answer-key|lesson-plan|run-sheet)\.html$/;
  const open = pages.filter(f => !staff.test(f) && /href="[^"]*(instructor-guide|instructor-notes|answer-key)/.test(fs.readFileSync(f, 'utf8'))).map(f => path.relative(dir, f));
  expect(open).toEqual([]);
  expect(fs.readFileSync(path.join(root, 'instructors/index.html'), 'utf8')).toContain('/courses/money-management/instructor-guide.html');
});

test('no page has an outside script, style or picture, a video, or old course names', () => {
  for (const f of pages) {
    const h = fs.readFileSync(f, 'utf8'), name = path.relative(dir, f);
    expect(h, name).not.toMatch(/<(script|img|iframe|video|source)[^>]+src="(https?:)?\/\//);
    expect(h, name).not.toMatch(/<link[^>]+href="(https?:)?\/\//);
    expect(h, name).not.toMatch(/<video|digital-literacy-2|\bDL2|dl2os/);
    expect(h, name).toContain('/shared/text-size.js');
  }
});

test('the blank financial form keeps every word of the saved statute form', () => {
  const law = fs.readFileSync(path.join(root, 'scripts/mm/law/wv-code-39B-3-101.txt'), 'utf8').split('\n');
  const words = s => s.replace(/_+/g, ' ').replace(/\(\s*\)/g, ' ').match(/[A-Za-z0-9§’]+/g).join(' ');
  const form = read('forms/financial-power-of-attorney.html').match(/<main>([\s\S]*)<\/main>/)[1].replace(/&#x27;/g, '’');
  expect(words(text(form))).toBe(words(law.slice(law.indexOf('State of West Virginia')).join(' ')));
});

test('the practice financial form keeps every word of the agent pages, with the signing line', () => {
  const law = fs.readFileSync(path.join(root, 'scripts/mm/law/wv-code-39B-3-101.txt'), 'utf8').split('\n');
  const headings = ['Agent’s Duties', 'Termination of Agent’s Authority', 'Liability of Agent'];
  const words = s => s.replace(/_+/g, ' ').match(/[A-Za-z0-9§’]+/g).join(' ');
  const part = read('practice/financial-form.html').match(/<section class="part" id="part-8"[\s\S]*?<\/section>/)[0];
  const boxes = [...part.matchAll(/<div class="official"><h3>[^<]*<\/h3>([\s\S]*?)<\/div>/g)].map(m => m[1]).join(' ').replace(/&#x27;/g, '’');
  expect(words(text(boxes))).toBe(words(law.slice(law.indexOf('Agent’s Duties')).filter(l => !headings.includes(l.trim())).join(' ')));
  expect(boxes).toMatch(/aria-label="blank"><\/span><span>by<\/span><span class="gap" role="img" aria-label="blank">/);
});

test('every Office file is a real zip package', () => {
  const files = fs.readdirSync(path.join(dir, 'files')).filter(f => !f.startsWith('.'));
  expect(files.length).toBe(15);
  for (const f of files) expect(fs.readFileSync(path.join(dir, 'files', f)).subarray(0, 2).toString(), f).toBe('PK');
});

test('each goal on the goals slide names the part where that goal is first taught', () => {
  for (let n = 1; n <= 6; n++) {
    const deck = read(`weeks/week-0${n}/presentation.html`);
    const shown = [...deck.match(/g-goal-rows[\s\S]*?<\/ol>/)[0].matchAll(/<b>Part (\d) · [^<]*:<\/b> (.*?)<\/span>/g)].map(m => [text(m[2]), +m[1]]);
    const first = {};
    for (const s of deck.split('<section').slice(1)) {
      const part = s.match(/Part (\d) of \d/), goals = [...s.matchAll(/Goal \d:<\/span> (.*?)<\/p>/g)];
      if (part) for (const g of goals) first[text(g[1])] ??= +part[1];
    }
    expect(shown.length, `week ${n}`).toBeGreaterThan(2);
    for (const [goal, part] of shown) expect(part, `week ${n}: ${goal}`).toBe(first[goal]);
  }
});

test('the Week 6 course review leaves no lines to write on', () => {
  const review = read('weeks/week-06/worksheet.html').split('<section').find(s => s.includes('Nothing to write'));
  expect(review).toContain('ANSWER TOGETHER');
  expect(review).not.toContain('My answer');
});

test('no lesson or worksheet tells learners to close the browser tab they still need', () => {
  for (const f of pages.filter(p => /week-0\d\/(presentation|worksheet)\.html$/.test(p))) expect(text(fs.readFileSync(f, 'utf8')), path.relative(dir, f)).not.toMatch(/on the browser tab to close it/);
});

test('the letterhead on reports and paper tests leaves out class details that are not set', () => {
  const Paper = require('../../courses/money-management/os/paper.js');
  const html = Paper.letterhead({ dateText: 'x' });
  expect(html).not.toMatch(/to be set/i);
  expect(html).not.toContain('<dd></dd>');
  expect(html).not.toContain('Location');
  expect(Paper.metaRows('x').map(r => r[0])).toEqual(['Course', 'Cohort', 'Instructor', 'Date']);
  const had = Paper.META.location;
  Paper.META.location = 'Room 1';
  try { expect(Paper.letterhead({ dateText: 'x' })).toContain('<dt>Location</dt><dd>Room 1</dd>'); } finally { Paper.META.location = had; }
});

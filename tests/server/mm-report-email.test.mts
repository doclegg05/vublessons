import { test } from 'node:test';
import assert from 'node:assert/strict';
import Items from '../../courses/money-management/os/items.js';
import Grade from '../../courses/money-management/os/grade.js';
import DL2Items from '../../courses/digital-literacy-2/os/items.js';
import * as PDFLib from '../../courses/digital-literacy-2/os/vendor/pdf-lib.min.js';
import { reportFromFields, buildAttachment } from '../../netlify/functions/_shared/report.mts';

function fields(form = 'pre') {
  const answers = Items[form].map(i => i.answer);
  if (form === 'post') answers[0] = answers[0] === 'A' ? 'B' : 'A';
  const r = Grade.grade(Items[form], answers);
  return { 'form-name': 'mm-' + form + 'test', 'bot-field': '', 'record-id': 'MM-' + form.toUpperCase() + '-20270128-1057-ST-1234abcd', student: 'SYNTHETIC Money Test', form: form + ' ' + Items.versions[form], started: '2027-01-28T14:30:00.000Z', submitted: '2027-01-28T14:57:00.000Z', score: r.correct + '/20', domains: r.byDomain.map(d => d.id + ':' + d.correct + '/' + d.total).join(' '), answers: answers.join(',') };
}
for (const form of ['pre', 'post']) test('Money Management ' + form + ' is graded with its own items and makes a two-page PDF', async () => {
  const { report } = reportFromFields(fields(form));
  assert.equal(report.result.correct, form === 'pre' ? 20 : 19);
  assert.deepEqual(report.result.byDomain.map(d => d.total), [3, 3, 3, 5, 4, 2]);
  assert.equal(report.items, Items[form]);
  const a = await buildAttachment(report);
  const pdf = await ((PDFLib as any).default || PDFLib).PDFDocument.load(a.bytes);
  assert.equal(pdf.getPageCount(), 2); assert.equal(pdf.getTitle(), report.recordId);
});
test('a record from one course is never graded as the other', () => {
  const mm = fields();
  assert.throws(() => reportFromFields({ ...mm, 'record-id': mm['record-id'].replace('MM-', 'DL2-') }));
  assert.throws(() => reportFromFields({ ...mm, 'form-name': 'dl2-pretest' }));
  assert.throws(() => reportFromFields({ ...mm, form: 'pre ' + DL2Items.versions.pre }));
  assert.throws(() => reportFromFields({ ...mm, 'record-id': 'XX-PRE-20270128-1057-ST-1234abcd' }));
  assert.throws(() => reportFromFields({ ...mm, score: '0/20' }));
});
test('no score bar covers the name of its topic', async () => {
  const Page = ((PDFLib as any).default || PDFLib).PDFPage.prototype, { drawText, drawRectangle } = Page;
  const names: any[] = [], bars: any[] = [];
  Page.drawText = function (s: string, o: any) { names.push({ s, end: o.x + o.font.widthOfTextAtSize(s, o.size), ...o }); return drawText.call(this, s, o); };
  Page.drawRectangle = function (o: any) { bars.push(o); return drawRectangle.call(this, o); };
  try { await buildAttachment(reportFromFields(fields()).report); } finally { Object.assign(Page, { drawText, drawRectangle }); }
  for (const d of Items.domains) {
    const name = names.find(n => n.s === d.name);
    assert.ok(name, d.name);
    const bar = bars.find(b => b.y === name.y && b.x > name.x && b.height === 6);
    assert.ok(bar && name.end + 4 <= bar.x, d.name + ' ends at ' + name.end + ', bar starts at ' + bar?.x);
  }
});

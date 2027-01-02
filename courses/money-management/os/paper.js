/* MM paper system: the official letterhead used by the graded report, answer keys,
 * printable tests and (as static copies) the worksheets. */
(function (global) {
  'use strict';
  /* Leave cohort dates or location blank until they are known: blank details are not printed. */
  var META = {
    state: 'WEST VIRGINIA', org: 'Veterans Upward Bound', trio: 'A TRIO program funded by the U.S. Department of Education',
    course: 'Money Management', cohort: '2027', instructor: 'Britt Legg',
    location: ''
  };
  function classDate(d) { return d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', year: 'numeric', timeZone: 'America/New_York' }); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function metaRows(date) {
    return [['Course', META.course], ['Cohort', META.cohort], ['Instructor', META.instructor], ['Date', date], ['Location', META.location]]
      .filter(function (row) { return row[0] === 'Date' || row[1]; });
  }
  function letterhead(opts) {
    var date = opts && opts.date ? classDate(opts.date) : (opts && opts.dateText) || '';
    var seal = (opts && opts.seal) || '/courses/money-management/os/img/vub-seal-360.png';
    return '<header class="letterhead"><div class="lh-bar" aria-hidden="true"></div>' +
      '<img class="lh-seal" src="' + seal + '" alt="Veterans Upward Bound seal">' +
      '<div class="lh-org"><div class="lh-state">' + META.state + '</div><div class="lh-name">' + META.org + '</div><div class="lh-trio">' + META.trio + '</div></div>' +
      '<dl class="lh-meta">' + metaRows(date).map(function (row) { return '<div><dt>' + row[0] + '</dt><dd>' + esc(row[1]) + '</dd></div>'; }).join('') +
      '</dl><div class="lh-rule" aria-hidden="true"></div></header>';
  }
  var api = { META: META, metaRows: metaRows, classDate: classDate, letterhead: letterhead, esc: esc };
  if (typeof module === 'object' && module.exports) module.exports = api; else global.MMPaper = api;
})(typeof window !== 'undefined' ? window : globalThis);

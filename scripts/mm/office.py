"""Write the course's Excel and Word files with the Python standard library only."""
import re
import zipfile
from html import escape

import ruth as R

STAMP = (2026, 12, 29, 9, 0, 0)  # fixed so a rebuild gives the same bytes


def _zip(path, files):
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, text in files.items():
            info = zipfile.ZipInfo(name, STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + text)


# ---------------------------------------------------------------- Excel

STYLES = ['text', 'head', 'money', 'bold', 'moneybold', 'title', 'date', 'note', 'input', 'moneyinput', 'dateinput']


def _styles():
    ns = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
    fonts = ('<fonts count="5"><font><sz val="14"/><name val="Calibri"/></font><font><b/><sz val="14"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>'
             '<font><b/><sz val="14"/><name val="Calibri"/></font><font><b/><sz val="18"/><color rgb="FF0A3161"/><name val="Calibri"/></font><font><i/><sz val="12"/><color rgb="FF46566D"/><name val="Calibri"/></font></fonts>')
    fills = ('<fills count="5"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
             '<fill><patternFill patternType="solid"><fgColor rgb="FF0A3161"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFFFF7DB"/></patternFill></fill>'
             '<fill><patternFill patternType="solid"><fgColor rgb="FFE8EDF5"/></patternFill></fill></fills>')
    line = '<{0} style="thin"><color rgb="FFB8C2D0"/></{0}>'
    borders = '<borders count="2"><border/><border>' + ''.join(line.format(s) for s in ('left', 'right', 'top', 'bottom')) + '</border></borders>'
    x = '<xf numFmtId="{0}" fontId="{1}" fillId="{2}" borderId="{3}" xfId="0" applyNumberFormat="1" applyFont="1" applyFill="1" applyBorder="1"{4}'
    xfs = [x.format(0, 0, 0, 1, '/>'), x.format(0, 1, 2, 1, ' applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf>'), x.format(164, 0, 0, 1, '/>'),
           x.format(0, 2, 4, 1, '/>'), x.format(164, 2, 4, 1, '/>'), x.format(0, 3, 0, 0, '/>'), x.format(165, 0, 0, 1, ' applyAlignment="1"><alignment horizontal="left"/></xf>'),
           x.format(0, 4, 0, 0, '/>'), x.format(0, 0, 3, 1, '/>'), x.format(164, 0, 3, 1, '/>'), x.format(165, 0, 3, 1, ' applyAlignment="1"><alignment horizontal="left"/></xf>')]
    return (f'<styleSheet xmlns="{ns}"><numFmts count="2"><numFmt numFmtId="164" formatCode="#,##0;\\-#,##0"/><numFmt numFmtId="165" formatCode="mmm\\ d"/></numFmts>{fonts}{fills}{borders}'
            f'<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="{len(xfs)}">{"".join(xfs)}</cellXfs>'
            '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>')


def _key(addr):
    c, r = re.match(r'([A-Z]+)(\d+)', addr).groups()
    return int(r), len(c), c


def _sheet(sh, first):
    rows = {}
    for addr, (value, style) in sh['cells'].items():
        rows.setdefault(_key(addr)[0], []).append((addr, value, STYLES.index(style)))
    data = ''
    for r in sorted(rows):
        cells = ''
        for addr, v, s in sorted(rows[r], key=lambda c: _key(c[0])):
            if v is None:
                cells += f'<c r="{addr}" s="{s}"/>'
            elif isinstance(v, tuple):  # (formula, result now)
                cells += f'<c r="{addr}" s="{s}"><f>{escape(v[0])}</f><v>{v[1]}</v></c>'
            elif isinstance(v, (int, float)):
                cells += f'<c r="{addr}" s="{s}"><v>{v}</v></c>'
            else:
                cells += f'<c r="{addr}" s="{s}" t="inlineStr"><is><t xml:space="preserve">{escape(v)}</t></is></c>'
        data += f'<row r="{r}">{cells}</row>'
    cols = ''.join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i, w in enumerate(sh['widths'], 1))
    selected = ' tabSelected="1"' if first else ''
    filt = f'<autoFilter ref="{sh["filter"]}"/>' if sh.get('filter') else ''
    return ('<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>'
            f'<sheetViews><sheetView workbookViewId="0"{selected}><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/><selection pane="bottomLeft" activeCell="{sh["active"]}" sqref="{sh["active"]}"/></sheetView></sheetViews>'
            f'<sheetFormatPr defaultRowHeight="20"/><cols>{cols}</cols><sheetData>{data}</sheetData>{filt}'
            '<pageMargins left="0.5" right="0.5" top="0.6" bottom="0.6" header="0.3" footer="0.3"/><pageSetup orientation="landscape" fitToWidth="1" fitToHeight="0"/></worksheet>')


def workbook(path, sheets):
    main = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
    rel = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    pk = 'http://schemas.openxmlformats.org/package/2006'
    n = range(1, len(sheets) + 1)
    names = ''
    for i in n:
        if sheets[i - 1].get('filter'):
            area = re.sub(r'([A-Z]+)([0-9]+)', r'$\1$\2', sheets[i - 1]['filter'])
            names += f'<definedName name="_xlnm._FilterDatabase" localSheetId="{i - 1}" hidden="1">' + "'" + sheets[i - 1]['name'] + "'!" + area + '</definedName>'
    files = {
        '[Content_Types].xml': f'<Types xmlns="{pk}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
        + ''.join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in n) + '</Types>',
        '_rels/.rels': f'<Relationships xmlns="{pk}/relationships"><Relationship Id="rId1" Type="{rel}/officeDocument" Target="xl/workbook.xml"/></Relationships>',
        'xl/workbook.xml': f'<workbook xmlns="{main}" xmlns:r="{rel}"><bookViews><workbookView activeTab="0"/></bookViews><sheets>' + ''.join(f'<sheet name="{escape(sheets[i - 1]["name"])}" sheetId="{i}" r:id="rId{i}"/>' for i in n) + '</sheets>' + (f'<definedNames>{names}</definedNames>' if names else '') + '<calcPr calcId="191029" fullCalcOnLoad="1"/></workbook>',
        'xl/_rels/workbook.xml.rels': f'<Relationships xmlns="{pk}/relationships">' + ''.join(f'<Relationship Id="rId{i}" Type="{rel}/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in n) + f'<Relationship Id="rId{len(sheets) + 1}" Type="{rel}/styles" Target="styles.xml"/></Relationships>',
        'xl/styles.xml': _styles(),
    }
    for i, sh in enumerate(sheets, 1):
        files[f'xl/worksheets/sheet{i}.xml'] = _sheet(sh, i == 1)
    _zip(path, files)


def _march(day):
    return 46082 + day - 1  # Excel's number for March 1, 2026


def money_log(state):
    """state: 'starter' (six rows and the totals left to do), 'finished', or 'blank'."""
    c = {a: (t, 'head') for a, t in zip(('A1', 'B1', 'C1', 'D1', 'E1', 'G1', 'H1'), ('Date', 'What it was', 'Category', 'Money in', 'Money out', 'Category', 'Total out'))}
    done = 0 if state == 'blank' else (R.TYPED_FROM if state == 'starter' else len(R.LOG))
    last = 41 if state == 'blank' else len(R.LOG) + 1
    for i in range(last - 1):
        r = i + 2
        if i < done:
            day, what, cat, inn, out = R.LOG[i]
            vals = [(_march(day), 'date'), (what, 'text'), (cat, 'text'), (inn, 'money'), (out, 'money')]
        else:
            vals = [(None, 'dateinput'), (None, 'input'), (None, 'input'), (None, 'moneyinput'), (None, 'moneyinput')]
        for col, v in zip('ABCDE', vals):
            c[f'{col}{r}'] = v
    t, l = last + 1, last + 2
    c[f'B{t}'], c[f'B{l}'] = ('Total', 'bold'), ('Left over', 'bold')
    for a in (f'A{t}', f'C{t}', f'A{l}', f'C{l}', f'D{l}'):
        c[a] = (None, 'bold')
    if state == 'starter':
        c[f'D{t}'] = c[f'E{t}'] = c[f'E{l}'] = (None, 'moneyinput')
    else:
        fin = state == 'finished'
        c[f'D{t}'] = ((f'SUM(D2:D{last})', R.MONEY_IN if fin else 0), 'moneybold')
        c[f'E{t}'] = ((f'SUM(E2:E{last})', R.MONEY_OUT if fin else 0), 'moneybold')
        c[f'E{l}'] = ((f'D{t}-E{t}', R.LEFT if fin else 0), 'moneybold')
    for i, cat in enumerate(R.CATEGORIES):
        c[f'G{i + 2}'] = (cat, 'text')
        now = sum(x[4] or 0 for x in R.LOG[:done] if x[2] == cat)
        c[f'H{i + 2}'] = ((f'SUMIF(C$2:C${last},G{i + 2},E$2:E${last})', now), 'money')
    c['G9'] = ('All categories', 'bold')
    c['H9'] = (('SUM(H2:H8)', sum(x[4] or 0 for x in R.LOG[:done])), 'moneybold')
    active = 'A15' if state == 'starter' else 'A2'
    return [dict(name='Money log', cells=c, widths=[11, 26, 16, 13, 14, 4, 18, 13], active=active, filter=f'A1:E{last}')]


def budget(state):
    head = ('Item', 'Need or want', 'Planned', 'Actual', 'Difference')
    c = {f'{col}1': (t, 'head') for col, t in zip('ABCDE', head)}
    for i, (item, kind, plan, act) in enumerate(R.BUDGET):
        r = i + 2
        todo = state == 'starter'
        blank = state == 'blank'
        c[f'A{r}'] = ('Apps and subscriptions' if blank and item == 'Photo app' else item, 'text')
        c[f'B{r}'] = (None, 'input') if (todo and 10 <= r <= 13) or blank else (kind or None, 'text')
        c[f'C{r}'] = (None, 'moneyinput') if blank or (todo and r == 15) else (plan, 'money')
        c[f'D{r}'] = (None, 'moneyinput') if blank or (todo and r in (3, 5, 9, 10)) else (act, 'money')
        c[f'E{r}'] = (None, 'moneyinput') if todo else ((f'C{r}-D{r}', 0 if blank else plan - act), 'money')
    if state == 'starter':
        plan_out, act_out = None, None
        for r, t in ((17, 'Total out'), (18, 'Money in'), (19, 'Left over')):
            c[f'A{r}'], c[f'B{r}'] = (t, 'bold'), (None, 'bold')
            c[f'E{r}'] = (None, 'bold')
            for col in 'CD':
                c[f'{col}{r}'] = (R.MONEY_IN, 'moneybold') if r == 18 else (None, 'moneyinput')
    else:
        fin = state == 'finished'
        for r, t in ((17, 'Total out'), (18, 'Money in'), (19, 'Left over')):
            c[f'A{r}'], c[f'B{r}'], c[f'E{r}'] = (t, 'bold'), (None, 'bold'), (None, 'bold')
        for col, out, left in (('C', R.PLANNED_OUT, R.PLANNED_LEFT), ('D', R.ACTUAL_OUT, R.ACTUAL_LEFT)):
            c[f'{col}17'] = ((f'SUM({col}2:{col}16)', out if fin else 0), 'moneybold')
            c[f'{col}18'] = (R.MONEY_IN, 'moneybold') if fin else (None, 'moneyinput')
            c[f'{col}19'] = ((f'{col}18-{col}17', left if fin else 0), 'moneybold')
    y = {'A1': ('Yearly bill', 'head'), 'B1': ('Month due', 'head'), 'C1': ('Amount', 'head')}
    for i, (what, month, amount) in enumerate(R.YEARLY):
        for col, v, s in (('A', what, 'text'), ('B', month, 'text'), ('C', amount, 'money')):
            y[f'{col}{i + 2}'] = (None, 'moneyinput' if s == 'money' else 'input') if state == 'blank' else (v, s)
    y['A5'], y['B5'], y['A6'], y['B6'] = ('Total for the year', 'bold'), (None, 'bold'), ('Set aside each month', 'bold'), (None, 'bold')
    if state == 'starter':
        y['C5'] = y['C6'] = (None, 'moneyinput')
    else:
        y['C5'] = (('SUM(C2:C4)', R.YEARLY_TOTAL if state == 'finished' else 0), 'moneybold')
        y['C6'] = (('C5/12', 35 if state == 'finished' else 0), 'moneybold')
    if state != 'starter':
        ref = "'Yearly bills'!C6"
        c['C15'] = ((ref, 35 if state == 'finished' else 0), 'money')
        c['E15'] = (('C15-D15', 0), 'money')
    return [dict(name='Budget', cells=c, widths=[26, 18, 14, 14, 14, 4, 16], active='B10' if state == 'starter' else 'A2'),
            dict(name='Yearly bills', cells=y, widths=[36, 16, 14], active='C5' if state == 'starter' else 'A2')]


# ---------------------------------------------------------------- Word

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
W14 = 'http://schemas.microsoft.com/office/word/2010/wordml'


def _wstyles():
    def st(sid, name, size, color, bold, before, after, extra=''):
        return (f'<w:style w:type="paragraph" w:styleId="{sid}"><w:name w:val="{name}"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="{before}" w:after="{after}"/>{extra}</w:pPr>'
                f'<w:rPr>{"<w:b/>" if bold else ""}<w:color w:val="{color}"/><w:sz w:val="{size}"/></w:rPr></w:style>')
    edge = ''.join(f'<w:{s} w:val="single" w:sz="6" w:space="0" w:color="8A8A8A"/>' for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    return (f'<w:styles xmlns:w="{W}"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/><w:sz w:val="28"/><w:lang w:val="en-US"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="259" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
            '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
            '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/><w:tblCellMar><w:left w:w="108" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
            + st('Heading1', 'heading 1', 40, '0A3161', True, 0, 120, '<w:outlineLvl w:val="0"/>') + st('Heading2', 'heading 2', 32, '0A3161', True, 280, 80, '<w:outlineLvl w:val="1"/>')
            + f'<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/><w:basedOn w:val="TableNormal"/><w:tblPr><w:tblBorders>{edge}</w:tblBorders></w:tblPr></w:style></w:styles>')


def _run(text, bold=False):
    return f'<w:r>{"<w:rPr><w:b/></w:rPr>" if bold else ""}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def para(text, style='', bold=False):
    ps = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ''
    return f'<w:p>{ps}{_run(text, bold) if text else ""}</w:p>'


_box = [0]


def tick(text, done=False):
    """A line with a box that Word checks when you click it."""
    _box[0] += 1
    mark = '\u2612' if done else '\u2610'
    return ('<w:p><w:pPr><w:ind w:left="454" w:hanging="454"/></w:pPr><w:sdt><w:sdtPr><w:rPr><w:rFonts w:ascii="MS Gothic" w:eastAsia="MS Gothic" w:hAnsi="MS Gothic"/></w:rPr>'
            f'<w:alias w:val="Check box"/><w:id w:val="{7000 + _box[0]}"/><w14:checkbox><w14:checked w14:val="{int(done)}"/><w14:checkedState w14:val="2612" w14:font="MS Gothic"/><w14:uncheckedState w14:val="2610" w14:font="MS Gothic"/></w14:checkbox></w:sdtPr>'
            f'<w:sdtContent><w:r><w:rPr><w:rFonts w:ascii="MS Gothic" w:eastAsia="MS Gothic" w:hAnsi="MS Gothic" w:hint="eastAsia"/></w:rPr><w:t>{mark}</w:t></w:r></w:sdtContent></w:sdt>{_run("  " + text)}</w:p>')


def table(head, rows, width=10080, header=True):
    w = width // len(head)
    def cell(t, h=False):
        shade = '<w:shd w:val="clear" w:color="auto" w:fill="DBE5F1"/>' if h else ''
        return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shade}</w:tcPr>{para(t, bold=h)}</w:tc>'
    out = f'<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="{width}" w:type="dxa"/><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>' + f'<w:gridCol w:w="{w}"/>' * len(head) + '</w:tblGrid>'
    if header:
        out += '<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>' + ''.join(cell(h, True) for h in head) + '</w:tr>'
    for row in rows:
        out += '<w:tr><w:trPr><w:cantSplit/></w:trPr>' + ''.join(cell(v, not header and i == 0) for i, v in enumerate(row)) + '</w:tr>'
    return out + '</w:tbl>' + para('')


def document(path, title, body, footer=''):
    pk = 'http://schemas.openxmlformats.org/package/2006'
    rel = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    ct = 'application/vnd.openxmlformats-officedocument.wordprocessingml'
    _zip(path, {
        '[Content_Types].xml': f'<Types xmlns="{pk}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="{ct}.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="{ct}.styles+xml"/><Override PartName="/word/footer1.xml" ContentType="{ct}.footer+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>',
        '_rels/.rels': f'<Relationships xmlns="{pk}/relationships"><Relationship Id="rId1" Type="{rel}/officeDocument" Target="word/document.xml"/><Relationship Id="rId2" Type="{pk}/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>',
        'docProps/core.xml': f'<cp:coreProperties xmlns:cp="{pk}/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>{escape(title)}</dc:title><dc:creator>WV Veterans Upward Bound</dc:creator></cp:coreProperties>',
        'word/_rels/document.xml.rels': f'<Relationships xmlns="{pk}/relationships"><Relationship Id="rId1" Type="{rel}/styles" Target="styles.xml"/><Relationship Id="rId2" Type="{rel}/footer" Target="footer1.xml"/></Relationships>',
        'word/styles.xml': _wstyles(),
        'word/footer1.xml': f'<w:ftr xmlns:w="{W}">{para(footer)}</w:ftr>',
        'word/document.xml': (f'<w:document xmlns:w="{W}" xmlns:w14="{W14}" xmlns:r="{rel}" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" mc:Ignorable="w14"><w:body>{body}'
                              '<w:sectPr><w:footerReference w:type="default" r:id="rId2"/><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1080" w:right="1080" w:bottom="1080" w:left="1080" w:header="500" w:footer="500" w:gutter="0"/></w:sectPr></w:body></w:document>'),
    })


NO_NUMBERS = 'Leave out full account numbers, passwords, PINs and Social Security numbers.'


def where_everything_is(path, state):
    blank = state == 'blank'
    body = para('Where everything is' + ('' if blank else ': ' + R.NAME), 'Heading1')
    body += para('Last updated: ' + ('________________' if blank else ('March 31' if state == 'finished' else ''))) + para(NO_NUMBERS)
    for heading, head, rows in R.WHERE:
        body += para(heading, 'Heading2')
        if blank:
            out = [[''] * len(head)] * (5 if heading in ('Accounts', 'Bills', 'Papers') else 4)
        else:
            out = [[row[0]] + [''] * (len(head) - 1) if (typed and state == 'starter') else row for row, typed in rows]
            if state == 'finished' and heading in R.WHERE_ADDED:
                out.append(R.WHERE_ADDED[heading])
        body += table(head, out)
    document(path, 'Where everything is', body, 'Keep this with your important papers. Tell one person you trust where it is.')


COVER_LINES = [('To', 'WV e-Directive Registry'), ('Fax', '844-616-1415'), ('From', R.NAME), ('Phone', R.PHONE), ('Pages, with this one', '4'), ('What is attached', 'Combined Medical Power of Attorney and Living Will')]


def cover_sheet(path, state):
    fill = {'starter': ('To', 'Phone'), 'finished': tuple(k for k, _ in COVER_LINES), 'blank': ('To', 'Fax')}[state]
    body = para('Fax or mail cover sheet', 'Heading1')
    if state != 'blank':
        body += para('PRACTICE ONLY. Ruth is not a real person. Do not send this page.', bold=True)
    body += table(['', ''], [[k, v if k in fill else ''] for k, v in COVER_LINES], header=False)
    body += para('Before you send it', 'Heading2')
    for t in ('The form is signed, witnessed and notarized.', '“Yes, I opt in” is marked on the form.', 'Every page of the form is here, in order.', 'I am sending a copy. The original stays with me.'):
        body += tick(t)  # left empty in the finished copy too: Ruth's form is practice and is never sent
    body += para('Mailing instead of faxing?', 'Heading2')
    for t in ('WV e-Directive Registry', '64 Medical Center Drive', 'PO Box 9022 Health Sciences North', 'Morgantown, WV 26506-9022'):
        body += para(t)
    body += para('Questions? Call the registry at 304-293-0695.')
    document(path, 'Registry cover sheet', body, 'Fax and mail details checked December 29, 2026. Confirm them before you send.')


FIRST_DAYS = [
    ('At home, call hospice. No hospice? Call 911. Then call close family.', 'Karen, then David'),
    ('Call the funeral home.', 'Sample Funeral Home, 304-555-0190'),
    ('Find the will and the blue folder.', 'Metal box, hall closet'),
    ('Ask the funeral home about certified death certificates.', 'Karen'),
    ('Tell Social Security, if the funeral home has not.', 'Karen'),
    ('Call the bank, insurance and pension.', 'David'),
]
BINDER = ['Where everything is (Week 3)', 'Budget and list of monthly bills (Weeks 1 and 2)', 'Medical form, or a note saying where it is (Week 4)', 'Financial power of attorney, or a note saying where it is (Week 5)',
          'Will, or a note saying where it is', 'Insurance policies and beneficiary forms', 'Birth, marriage and military papers', 'Funeral or burial wishes', 'People to call']


def binder(path, state):
    blank = state == 'blank'
    who = '' if blank else ': ' + R.NAME
    body = para('Family binder' + who, 'Heading1') + para(NO_NUMBERS) + para('The first days', 'Heading2')
    typed = (1, 4, 5)
    rows = [[f'{i + 1}. {t}', '' if blank or (state == 'starter' and i in typed) else v] for i, (t, v) in enumerate(FIRST_DAYS)]
    body += table(['What to do', 'Who, or where to look'], rows)
    body += para('What goes in the binder', 'Heading2')
    for t in BINDER:
        body += tick(t)  # the class reads this list and checks nothing
    body += para('Who knows where this binder is', 'Heading2') + para('____________________' if blank else ('Karen Mills' if state == 'finished' else ''))
    document(path, 'Family binder', body, 'Keep the binder somewhere safe that your family can reach. A bank safe-deposit box may be hard to open right away.')


FILES = {
    1: ('week-1-money-log-starter.xlsx', 'week-1-money-log-finished.xlsx', 'blank-money-log.xlsx', 'Money log', 'excel'),
    2: ('week-2-budget-starter.xlsx', 'week-2-budget-finished.xlsx', 'blank-budget.xlsx', 'Budget', 'excel'),
    3: ('week-3-where-everything-is-starter.docx', 'week-3-where-everything-is-finished.docx', 'blank-where-everything-is.docx', 'Where everything is', 'word'),
    5: ('week-5-registry-cover-sheet-starter.docx', 'week-5-registry-cover-sheet-finished.docx', 'blank-registry-cover-sheet.docx', 'Registry cover sheet', 'word'),
    6: ('week-6-family-binder-starter.docx', 'week-6-family-binder-finished.docx', 'blank-family-binder.docx', 'Family binder', 'word'),
}


def write_all(folder):
    makers = {1: lambda p, s: workbook(p, money_log(s)), 2: lambda p, s: workbook(p, budget(s)), 3: where_everything_is, 5: cover_sheet, 6: binder}
    for week, names in FILES.items():
        for name, state in zip(names, ('starter', 'finished', 'blank')):
            _box[0] = 0
            makers[week](folder / name, state)

"""Helpers the week files share: one function per slide kind, plus the steps every week repeats."""
import ruth as R
from office import FILES

FOLDER = 'Money class'
APPS = {'word': 'Microsoft Word', 'excel': 'Microsoft Excel', 'edge': 'Microsoft Edge', 'form': 'the practice form', 'paper': 'your handout'}
TITLES = {1: 'Where the money goes', 2: 'A budget that works', 3: 'Where everything is', 4: 'Your medical wishes', 5: 'Money decisions and the registry', 6: 'Ready for family, ready to sign', 7: 'Test day'}
BASE = '/courses/money-management'


def step(title, actions, see, draw=None, stuck=None, notes='', app=None, card=None, write=None, card_head=None, write_head=None):
    """One projected step: one or two short actions, then what success looks like."""
    assert 1 <= len(actions) <= 2, title
    assert draw or card or write, title
    return dict(kind='step', title=title, actions=actions, see=see, draw=draw, stuck=stuck, notes=notes, app=app, card=card, write=write, card_head=card_head, write_head=write_head)


def screen(title, items, draw, notes):
    return dict(kind='map', title=title, items=items, draw=draw, notes=notes)


def tell(title, points, notes, app=None, label=None):
    assert len(points) <= 4, title
    return dict(kind='tell', title=title, points=points, notes=notes, app=app, label=label)


def read(title, paras, notes, foot=None, app=None):
    return dict(kind='read', title=title, paras=paras, notes=notes, foot=foot, app=app)


def check(question, choices, answer, why, app=None):
    assert len(choices) == 3
    return dict(kind='check', question=question, choices=choices, answer=answer, why=why, app=app)


def ready(week, extra=None):
    """Open the course site and this week's worksheet."""
    steps = [
        step('Open the course website', ['Click [Microsoft Edge] on the taskbar at the bottom.', 'Click the address bar. Type «vublessons.com» and press {Enter}. On the [Money Management] card, click [Open course].'],
             'a page titled [Money Management].', ('course_page', dict(target='course')),
             stuck=('No Edge on the taskbar?', 'Press the {Windows} key, type «Edge» and press {Enter}.'),
             notes='If the lab browser opens to another page, the address bar is still the long box at the top.'),
        step(f'Open the Week {week} worksheet', [f'Scroll down to [Week {week}].', 'Click [Worksheet].'],
             f'a page titled [Week {week} · Worksheet].', ('course_page', dict(target='worksheet', week=week, title=TITLES[week])),
             stuck=(f'Cannot find Week {week}?', 'Roll the mouse wheel toward you to scroll down. The weeks are in order.'),
             notes='A printed copy works too. To get back to the course page, click the back arrow at the top left.'),
    ]
    return dict(title='Open the worksheet', what='The worksheet has every step from today, with a box to check for each one.', steps=steps + (extra or []))


def open_starter(week, on_course_page=False):
    """Download this week's starter, allow editing, and save it in the class folder.
    on_course_page: the step before this one already returned to the course page."""
    starter, _, _, name, app = FILES[week]
    kind = {'excel': 'Excel Workbook (*.xlsx)', 'word': 'Word Document (*.docx)'}[app]
    prog = {'excel': 'Excel', 'word': 'Word'}[app]
    first = week == 1
    out = [
        step('Open the starter file', [f'On the course page, under [Week {week}], click [Starter file].', 'In the [Downloads] box, click [Open file].'] if on_course_page else
             ['Click the back arrow to return to the course page.', f'Under [Week {week}], click [Starter file]. In the [Downloads] box, click [Open file].'],
             f'the file opening in {prog}.', ('course_page', dict(target='starter', week=week, title=TITLES[week], starter=starter)), app='edge',
             stuck=('It opened inside the browser?', f'Look at the top for [Download] or [Open in desktop app], click it, then click [Open file].'),
             notes='The starter already has everything from earlier weeks, so anyone who missed a class is ready to go.'),
        step('Allow editing', ['Look for a yellow bar at the top.', 'Click [Enable Editing].'],
             'the yellow bar disappears.', ('enable_editing', dict(app=app, doc=starter.rsplit('.', 1)[0])),
             stuck=('No yellow bar?', 'Your computer already trusts the file. Go on to the next step.'),
             notes='The bar shows on any file from the internet. This one is ours, so it is fine to click.'),
        step('Open the Save As box', ['Click [File] at the top left.', 'Click [Save As], then click [Browse].'],
             'a box titled [Save As].', ('file_menu', dict(app=app, step='both')),
             stuck=('Not sure where File is?', 'It is the first word in the row of tabs, above the buttons.'),
             notes='We save a copy with a short name so everyone can find it.'),
    ]
    where = dict(location=['This PC', 'Documents'], savetype=kind, app=app)
    if first:
        out += [
            step('Make the class folder', ['On the left side of the box, click [Documents].', f'Click [New folder]. Type «{FOLDER}» and press {{Enter}}.'],
                 f'a new folder named [{FOLDER}].', ('save_as_dialog', dict(items=[(FOLDER, 'folder')], targets=['documents', 'newfolder'], **where)),
                 stuck=('The folder is called New folder?', f'Right-click it, choose [Rename], type «{FOLDER}» and press {{Enter}}.'),
                 notes='Every file in this course goes in this folder. It holds Ruth\'s made-up files only.'),
            step('Open the class folder', [f'Double-click [{FOLDER}].'], f'[{FOLDER}] at the end of the address at the top of the box.',
                 ('save_as_dialog', dict(location=['This PC', 'Documents', FOLDER], items=[], savetype=kind, app=app, targets=[])),
                 notes='Double-click means two quick clicks. If it does not open, try again a little faster.'),
        ]
    else:
        out.append(step('Open the class folder', ['On the left side of the box, click [Documents].', f'Double-click [{FOLDER}].'], f'[{FOLDER}] at the end of the address at the top of the box.',
                        ('save_as_dialog', dict(items=[(FOLDER, 'folder')], targets=['documents', f'folder:{FOLDER}'], **where)),
                        stuck=(f'No {FOLDER} folder?', f'Click [New folder], type «{FOLDER}» and press {{Enter}}. Then double-click it.'),
                        notes='A learner at a different computer this week makes the folder again. Nothing is lost.'))
    out.append(step('Name it and save', ['Click in the [File name] box. Press {Ctrl} and {A} together.', f'Type «{name}». Click [Save].'],
                    f'«{name}» at the very top of the window.', ('save_as_dialog', dict(location=['This PC', 'Documents', FOLDER], items=[], filename=name, savetype=kind, app=app, targets=['filename', 'save'])),
                    stuck=('A box asks to replace a file?', 'Someone used this name before. Click [No], add your first name after it, and save again.'),
                    notes=f'Check a few screens: the top of the window should read {name}.'))
    return out


def save_and_close(app, name):
    return step('Save and close', ['Press {Ctrl} and {S} together to save.', 'Click the [X] at the top right to close the window.'],
                'your desktop or the course page. If a box asks, click [Save].', ('save_as_dialog', dict(location=['This PC', 'Documents', FOLDER], items=[(name, app)], filename=name, savetype={'excel': 'Excel Workbook (*.xlsx)', 'word': 'Word Document (*.docx)'}[app], app=app, targets=[])),
                app=app, notes=f'{name} stays in Documents, in the {FOLDER} folder. It holds only Ruth\'s made-up information.')


# ---------------------------------------------------------------- Excel pictures from Ruth's real figures

def money(v):
    return '' if v is None else f'{v:,}'


def log(rows, active=None, formula=None, targets=(), upto=19, extra=None):
    """The Money log, rows given as (first, last). Entries after `upto` are still blank."""
    cells = dict(zip(('A1', 'B1', 'C1', 'D1', 'E1'), ('Date', 'What it was', 'Category', 'Money in', 'Money out')))
    for i, (day, what, cat, inn, out) in enumerate(R.LOG[:upto], 2):
        cells.update({f'A{i}': f'Mar {day}', f'B{i}': what, f'C{i}': cat, f'D{i}': money(inn), f'E{i}': money(out)})
    cells.update({'B21': 'Total', 'B22': 'Left over'})
    cells.update(extra or {})
    listed = [1] + list(range(rows[0], rows[1] + 1)) if rows[0] > 1 else list(range(1, rows[1] + 1))
    return ('sheet', dict(cells=cells, active=active, formula=formula, targets=targets, rows=listed, widths=(1.45, 1.95, 1.3, 1.25, 1.35), book='Money log', tab='Money log'))


def bud(rows, active=None, formula=None, targets=(), extra=None, hide=(), diff=True):
    """The Budget sheet. hide: cells still empty."""
    cells = dict(zip(('A1', 'B1', 'C1', 'D1', 'E1'), ('Item', 'Need or want', 'Planned', 'Actual', 'Difference')))
    for i, (item, kind, plan, act) in enumerate(R.BUDGET, 2):
        cells.update({f'A{i}': item, f'B{i}': kind, f'C{i}': money(plan), f'D{i}': money(act), f'E{i}': money(plan - act) if diff else ''})
    cells.update({'A17': 'Total out', 'C17': money(R.PLANNED_OUT), 'D17': money(R.ACTUAL_OUT), 'A18': 'Money in', 'C18': money(R.MONEY_IN), 'D18': money(R.MONEY_IN), 'A19': 'Left over', 'C19': money(R.PLANNED_LEFT), 'D19': money(R.ACTUAL_LEFT)})
    for h in hide:
        cells[h] = ''
    cells.update(extra or {})
    listed = [1] + list(range(rows[0], rows[1] + 1)) if rows[0] > 1 else list(range(1, rows[1] + 1))
    return ('sheet', dict(cells=cells, active=active, formula=formula, targets=targets, rows=listed, widths=(1.9, 1.5, 1, 1, 1.2), book='Budget', tab='Budget', tabs=['Budget', 'Yearly bills']))


LEGAL = 'This class is education, not legal advice. For advice about your own situation, talk with an attorney or legal aid.'
PASS = 'You may pass on any question, step out at any time, or choose none of these forms.'


def open_practice(week, form):
    name = {'medical': 'Practice medical form', 'financial': 'Practice financial form'}[form]
    return [step('Open the practice form', ['Click the back arrow to return to the course page.', f'Under [Week {week}], click [Practice form].'], f'a page titled [{name}], with a red bar at the top.',
                 ('course_page', dict(target='practice', week=week, title=TITLES[week])), app='edge', stuck=('Not on the course page?', 'Click the address bar, type «vublessons.com» and press {Enter}. Then open [Money Management].'),
                 notes='The red bar stays at the top the whole time. It says: practice form, not valid, do not sign.')]


def close_practice():
    """Leave by the back arrow. Closing the tab would also close the course page and lose what was typed on the worksheet."""
    return step('Close the practice form', ['Click [Start over] at the top to clear every box.', 'Click the back arrow at the top left.'], 'the course page. Nothing on the practice form was saved.', None,
                stuck=('Still on the practice form?', 'Click the back arrow one more time.'),
                card=['The real forms are on paper.', 'They stay with you, not on this computer.'], card_head='Remember', app='form', notes='Keep the browser tab open. Closing it clears anything typed on the worksheet. The practice form also clears itself when you leave it. Collect nothing.')

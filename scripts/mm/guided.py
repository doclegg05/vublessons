"""Render one Money Management week: deck, worksheet, answer guide, lesson plan, run sheet and notes.

Copied from the guided Digital Literacy Level 2 engine, then simplified: no video, and every part of a class
is a "segment" holding a list of slides. Content lives in week1.py to week6.py. Drawings come from ui.py.

Slide kinds inside a segment (see kit.py for the helpers that make them):
  step   one or two actions plus "You should see", with a drawing, a card of lines to type, or a writing prompt
  map    parts of the screen to point at
  tell   up to four numbered points
  read   official wording, read aloud together
  check  a question the class answers together

Inline markup: [Label] on-screen name, {Key} keyboard key, «text» exact text.
"""
import html
import inspect
import re

import ui

BASE = '/courses/money-management'
WEEKS = 7


def e(t):
    return html.escape(str(t), quote=True)


def md(t):
    t = e(t)
    t = re.sub(r'\[([^\]]+)\]', r'<b class="ui-name">\1</b>', t)
    t = re.sub(r'\{([^}]+)\}', r'<kbd>\1</kbd>', t)
    return re.sub(r'«([^»]+)»', r'<span class="typed">\1</span>', t)


def plain(t):
    return re.sub(r'[\[\]{}«»]', '', t)


def end(text):
    return text if text[-1:] in ('.', '?', '!') else text + '.'


def drawing(spec):
    name, kwargs = spec
    fn = getattr(ui, name)
    unknown = set(kwargs) - set(inspect.signature(fn).parameters)
    assert not unknown, f'{name}: {unknown}'
    return fn(**kwargs)


def letterhead(n):
    return (f'<header class="letterhead"><div class="lh-bar" aria-hidden="true"></div><img class="lh-seal" src="{BASE}/os/img/vub-seal-360.png" alt="Veterans Upward Bound seal">'
            '<div class="lh-org"><div class="lh-state">WEST VIRGINIA</div><div class="lh-name">Veterans Upward Bound</div><div class="lh-trio">A TRIO program funded by the U.S. Department of Education</div></div>'
            f'<dl class="lh-meta"><div><dt>Course</dt><dd>Money Management</dd></div><div><dt>Week</dt><dd>{n} of {WEEKS}</dd></div><div><dt>Instructor</dt><dd>Britt Legg</dd></div></dl><div class="lh-rule" aria-hidden="true"></div></header>')


def app_tag(w, key):
    if not key:
        return '<span class="app">Money Management</span>'
    prefix = 'Working with:' if key == 'paper' else 'Working in:'
    return f'<span class="app app-{key}">{ui.app_badge(key, "sm")}<span>{prefix} <b>{e(w["apps"][key])}</b></span></span>'


def picture(spec):
    return f'<div class="g-draw" data-visual>{drawing(spec)}</div>'


def row(text, right):
    """Words on the left, the picture (or the lines to type) on the right."""
    pic = right.startswith('<div class="g-draw"')
    return (f'<div class="g-row{" has-pic" if pic else ""}"><div class="g-text">{text}</div>{right}</div>'
            + ('<button type="button" class="enl" aria-pressed="false">Enlarge picture</button>' if pic else ''))


def points(items):
    return '<ol class="rows points">' + ''.join(f'<li class="build"><div class="g-pt">{md(x)}</div></li>' for x in items) + '</ol>'


def page(n, title, body, private=False, actions=''):
    """A letter-size paper page on VUB letterhead."""
    cls = 'mission-paper guided-paper' + (' run-sheet' if title == 'Instructor run sheet' else '')
    robots = '<meta name="robots" content="noindex">' if private else ''
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week {n} · {e(title)} · Money Management · VUB</title>{robots}'
            + ''.join(f'<link rel="stylesheet" href="{BASE}/os/{c}.css">' for c in ('fonts', 'paper', 'mission-paper', 'guided')) + '</head>'
            f'<body class="{cls}"><nav class="paper-actions no-print" aria-label="Week resources"><button type="button" data-print>Print / Save as PDF</button>{actions}'
            f'<a href="{BASE}/index.html">Course home</a></nav>'
            f'<main class="paper-doc">{letterhead(n)}<h1>Week {n} · {e(title)}</h1>{body}</main><script src="{BASE}/os/mission-paper.js"></script><script src="/shared/text-size.js"></script></body></html>')


def build_week(n, w, target):
    slides, starts, jumps, schedule = [], [], [], []
    goals = w['goals']
    parts = w['parts']
    clock = [0]

    def add(title, body, phase, stage='', notes='', app=None, kind='', kicker=''):
        i = len(slides) + 1
        kick = f'<span class="g-kicker">{e(kicker)}</span>' if kicker else ''
        big = ' style="--big:5.6cqw"' if kind == 'opener' and len(title) > 24 else ''
        slides.append(
            f'<section class="slide g-slide{" g-" + kind if kind else ""}" id="slide-{i}" data-phase="{phase}" data-stage="{stage}" data-k="{kind}" aria-labelledby="s{i}">'
            f'<div class="panel"><div class="hud">{app_tag(w, app)}<span class="wk">Week {n}</span>{kick}</div>'
            f'<h1 id="s{i}" tabindex="-1"{big}>{md(title)}</h1>{body}</div>'
            f'<aside class="notes"><h2>{e(plain(title))}</h2><p>{e(notes)}</p></aside></section>')

    def begin(jump):
        starts.append(len(slides))
        jumps.append(jump)
        return len(slides) + 1

    def finish(first, minutes, label):
        schedule.append((clock[0], clock[0] + minutes, label, f'{first}–{len(slides)}'))
        clock[0] += minutes

    def check_slide(c, app, kicker):
        buttons = ''.join(f'<button type="button" data-choice="{j}"><b>{chr(65 + j)}</b><span class="ch">{e(ch)}</span><small></small></button>' for j, ch in enumerate(c['choices']))
        short = ' short' if max(len(x) for x in c['choices']) < 9 else ''
        add(c['question'], f'<div class="mission-check{short}" data-answer="{c["answer"]}" data-why="{e(c["why"])}">{buttons}'
            '<p class="mission-feedback" role="status">Choose an answer, then explain your reason.</p><button type="button" class="check-reset">Try again</button></div>',
            'evaluate', 'review', f'Ask everyone to choose before you select an answer. Correct answer: {end(c["choices"][c["answer"]])} {c["why"]}', app, 'check', kicker)

    def step_slide(s, app, kicker):
        acts = '<ol class="g-actions">' + ''.join(f'<li class="build"><div>{md(a)}</div></li>' for a in s['actions']) + '</ol>'
        see = f'<p class="g-see build"><span>You should see:</span> {md(s["see"])}</p>'
        if s.get('card'):
            right = f'<div class="g-card" data-visual role="group" aria-label="Lines to type"><p class="g-card-head">{e(s.get("card_head") or "Type this:")}</p>' + ''.join(f'<p>{e(x)}</p>' for x in s['card']) + '</div>'
        elif s.get('write'):
            right = f'<div class="g-write" data-visual><p class="g-card-head">{e(s.get("write_head") or "On your worksheet:")}</p><p>{md(s["write"])}</p><p class="g-blank" aria-hidden="true">______</p></div>'
        else:
            right = picture(s['draw'])
        stuck = s.get('stuck')
        note = s.get('notes', '') + (f' If stuck: {plain(stuck[0])} {plain(stuck[1])}' if stuck else '')
        add(s['title'], row(acts + see, right), 'practice', 'do', note.strip(), s.get('app') or app, 'step', kicker)

    def run(items, app, name):
        """Add a list of slides. Steps are numbered; the rest carry a short label."""
        total = sum(1 for s in items if s['kind'] == 'step')
        at = 0
        for s in items:
            a = s.get('app') or app
            if s['kind'] == 'step':
                at += 1
                step_slide(s, app, f'{name} · Step {at} of {total}')
            elif s['kind'] == 'map':
                add(s['title'], row('<ol class="g-map-list">' + ''.join(f'<li class="build"><div>{md(x)}</div></li>' for x in s['items']) + '</ol>', picture(s['draw'])), 'practice', 'do', s['notes'], a, 'map', f'{name} · Know your screen')
            elif s['kind'] == 'tell':
                add(s['title'], points(s['points']), 'present', 'tell', s['notes'], a, 'tell', f'{name} · {s.get("label") or "Why it matters"}')
            elif s['kind'] == 'read':
                foot = f'<p class="g-foot">{md(s["foot"])}</p>' if s.get('foot') else ''
                add(s['title'], '<div class="g-read">' + ''.join(f'<p>{md(x)}</p>' for x in s['paras']) + f'</div>{foot}', 'present', 'tell', s['notes'], a, 'reading', f'{name} · Read together')
            else:
                check_slide(s, a, f'{name} · Check')

    def segment(g):
        first = begin(g['jump'])
        run(g['slides'], g.get('app'), g['name'])
        finish(first, g['minutes'], g['label'])

    # Opening: welcome, warm-up, goals, plan.
    first = begin('Welcome and goals')
    sc = w['scene']
    add(w['title'], f'<p class="open-sub">{e(w["hero"])}</p><div class="mm-scene"><p class="mm-scene-h">{e(sc["head"])}</p>' + ''.join(f'<p>{e(x)}</p>' for x in sc['lines']) + '</div>',
        'warm-up', kind='opener', notes='Welcome learners by name. The class works together: you show each step on the projector and everyone does it at their own computer. Press the right arrow for each action. F is full screen, N shows notes, Z enlarges a picture and O shows all slides. ' + w.get('hero_notes', ''))
    add('Start with what you know.', f'<div class="sheet"><p class="mission-prompt">{e(w["warm"])}</p><p>Share one example. Passing is welcome.</p></div>', 'warm-up', kind='warm', notes=w['warm_notes'])
    part_of = {g: k for k, p in reversed(list(enumerate(parts))) for g in p['goals']}  # the part where each goal starts
    assert all(parts[part_of[k]]['app'] == g['app'] for k, g in enumerate(goals)), (n, part_of)
    rows = '<ol class="rows g-goal-rows">' + ''.join(
        f'<li>{ui.app_badge(g["app"], "sm")}<span><b>Part {part_of[k] + 1} · {e(w["apps"][g["app"]].replace("Microsoft ", ""))}:</b> {md(g["short"])}.</span></li>' for k, g in enumerate(goals)) + '</ol>'
    add("Today's goals", f'<p class="g-lead">By the end of class, you can:</p>{rows}<p class="g-foot">{e(w["goals_foot"])}</p>', 'intro', kind='goals', notes=w['goals_notes'])
    add('How today works.', points(['Watch the step on the big screen.', 'Do the same step on your computer.', 'Check [You should see]. Not the same? Raise your hand.']) +
        f'<p class="g-foot">The colored box at the top of every slide names what you are working in, like {app_tag(w, w["example_app"])}.</p>', 'intro', kind='how',
        notes='We use Ruth Dawson\'s made-up information all the way through class. Nobody shares their own numbers, papers or wishes. Wait for every screen to match before you move on.')
    finish(first, w['open_minutes'], 'Welcome, goals and plan')

    r = w['ready']
    segment(dict(jump='Before we start', name='Before we start', app='edge', minutes=w['ready_minutes'], label='Before we start: ' + r['title'][0].lower() + r['title'][1:], slides=r['steps']))
    for g in w.get('before', ()):
        segment(g)

    for k, p in enumerate(parts, 1):
        app, name = p['app'], w['apps'][p['app']]
        first = begin(f'Part {k}: {p["jump"]}')
        lead = ('Still working ' if p.get('still') else 'Now working ') + ('with' if app == 'paper' else 'in')
        goal_lines = ''.join(f'<p class="g-goal"><span class="g-label">Goal {g + 1}:</span> {md(goals[g]["short"])}.</p>' for g in p['goals'])
        add(f'{lead}: {name}', f'<div class="orient">{ui.app_badge(app, "lg")}<div><p class="g-what">{md(p["what"])}</p><p><span class="g-label">{p.get("make_label") or "You will make"}:</span> {md(p["make"])}</p>{goal_lines}</div></div>',
            'present', 'tell', f'Part {k} of {len(parts)}. Say out loud what we are working {"with" if app == "paper" else "in"}. {p.get("open_note", "")}'.strip(), app, 'orient', f'Part {k} of {len(parts)}')
        run(p['slides'], app, f'Part {k}')
        finish(first, w['minutes'][k - 1], f'Part {k} · {name}: {p["title"]}')

    wr = w['wrap']
    for g in w.get('after', ()):
        if g.get('before_wrap'):
            segment(g)
    first = begin('Wrap-up')
    add('Done early? Try one more together.', points(w['early']['points']), 'practice', '', w['early']['notes'], w['early'].get('app'), 'early', 'Extra round')
    run(wr['steps'], wr['steps'][0].get('app') if wr['steps'] else None, 'Wrap-up')
    add('Show your instructor.', '<ol class="rows points">' + ''.join(f'<li><div class="g-pt">{md(x)}</div></li>' for x in wr['show']) + '</ol>', 'evaluate', '', wr['show_notes'], None, 'show', 'Wrap-up')
    add('I can…', '<ul class="rows">' + ''.join(f'<li>{ui.app_badge(g["app"], "sm")}<span>{md(g["short"])}.</span></li>' for g in goals) + '</ul><p class="g-foot">Check each box on your worksheet that you can do now.</p>', 'apply', '',
        'Name one thing each learner did well. Anything unchecked is the first thing to practice next week.', None, 'ican', 'Wrap-up')
    home_link = '<a href="home-sheet.html">Do yours at home</a>' if w.get('home_sheet') else ''
    add('Take it home.', f'<div class="sheet"><p class="g-take">{md(wr["home"])}</p><div class="mission-actions"><a href="worksheet.html">Keep your worksheet</a> {home_link}</div></div>', 'apply', '', wr['home_notes'], None, 'home', 'Wrap-up')
    if not any(not g.get('before_wrap') for g in w.get('after', ())):
        add('Class complete.', f'<div class="sheet"><p>{e(w["done"])}</p><div class="mission-actions"><a href="{BASE}/index.html">Return to course home</a></div></div>', 'apply', '', 'Thank everyone. Close Ruth\'s files on every computer.', None, 'done')
    finish(first, w['wrap_minutes'], 'Wrap-up: extra round, check, I can, take it home')
    for g in w.get('after', ()):
        if not g.get('before_wrap'):
            segment(g)
    assert clock[0] == 120, (n, clock[0])

    # Deck page.
    options = ''.join(f'<option value="{at}">{e(t)}</option>' for at, t in zip(starts, jumps))
    nav = ('<nav class="ctl" aria-label="Presentation controls"><button type="button" data-menu aria-expanded="false" aria-controls="menu">Menu</button><div class="menu" id="menu" hidden>'
           f'<label>Jump to<select data-jump>{options}</select></label><button type="button" data-notes aria-expanded="false">Notes (N)</button><button type="button" data-full>Full screen (F)</button>'
           '<div class="vub-appbar"><div class="vub-textsize" role="group" aria-label="Text size"><button type="button" data-vub-textsize-minus aria-label="Decrease text size">A−</button><button type="button" data-vub-textsize-plus aria-label="Increase text size">A+</button></div></div>'
           f'<a href="{BASE}/index.html">Course home</a></div>'
           '<button type="button" data-over aria-pressed="false">All slides</button><button type="button" data-prev>Back</button><button type="button" data-next>Next</button><span class="count"></span></nav>')
    head = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Week {n} · {e(w["title"])} · Money Management · VUB</title>'
            + ''.join(f'<link rel="stylesheet" href="{BASE}/os/{c}.css">' for c in ('fonts', 'ui-drawings', 'homeplace')) + '</head>')
    (target / 'presentation.html').write_text(
        head + f'<body class="mm-deck"><a class="skip" href="#main">Skip to lesson</a><div class="deck"><img class="land far" src="{BASE}/os/img/ridges.svg" alt=""><img class="land near" src="{BASE}/os/img/homeplace.svg" alt="">'
        f'<main id="main" tabindex="-1" class="slides" aria-label="Week {n} presentation">' + ''.join(slides)
        + f'</main>{nav}<div class="bar" aria-hidden="true"><i></i></div></div><aside class="notes-panel" aria-label="Instructor notes" hidden></aside><script src="{BASE}/os/deck.js"></script><script src="/shared/text-size.js"></script></body></html>')

    # Worksheet and answer guide.
    actions = '<a href="presentation.html#1">Lesson</a><a href="worksheet.html">Worksheet</a>' + ('<a href="home-sheet.html">Do yours at home</a>' if w.get('home_sheet') else '')
    used = set()

    def steps_list(items):
        out, k = '<ol class="mission-steps">', 0
        for s in items:
            if s['kind'] == 'read':
                out += f'<li class="g-ws-read"><div class="d"><b class="act">Read together: {md(s["title"])}</b><blockquote>' + ''.join(f'<p>{md(x)}</p>' for x in s['paras']) + '</blockquote></div></li>'
            if s['kind'] != 'step':
                continue
            k += 1
            extra = ''
            if s.get('card'):
                extra = '<span class="g-type-card">' + '<br>'.join(e(x) for x in s['card']) + '</span>'
            if s.get('write'):
                fid = 'write-' + re.sub(r'[^a-z0-9]+', '-', plain(s['title']).lower()).strip('-')
                while fid in used:
                    fid += '-2'
                used.add(fid)
                extra += f'<label class="g-write-label" for="{fid}">{md(s["write"])}</label><textarea class="worksheet-input" id="{fid}" rows="1"></textarea><span class="print-answer"></span>'
            out += (f'<li><span class="n">{k}</span><div class="d"><b class="act">{md(end(s["title"]))}</b> {" ".join(md(a) for a in s["actions"])}{extra}<span class="see">{md(s["see"])}</span></div>'
                    f'<label class="box"><input type="checkbox"><span class="visually-hidden">Done: {e(plain(s["title"]))}</span></label></li>')
        return out + '</ol>'

    def stuck_box(pairs):
        return '<div class="stuck"><h4>IF YOU GET STUCK</h4>' + ''.join(f'<p><b>{md(a)}</b> {md(b)}</p>' for a, b in pairs) + '</div>' if pairs else ''

    def check_box(cs, write=True):
        """write: leave a line for each answer. The course review is spoken, so it has none."""
        line = '<p>My answer: <span class="ln"></span></p>' if write else ''
        return f'<div class="check"><h4>{"CHECK YOURSELF" if write else "ANSWER TOGETHER"}</h4>' + ''.join(
            f'<p>{e(c["question"])}</p><p>' + ' · '.join(f'{chr(65 + j)}. {e(ch)}' for j, ch in enumerate(c['choices'])) + f'</p>{line}' for c in cs) + '</div>' if cs else ''

    def stucks(items):
        return [s['stuck'] for s in items if s['kind'] == 'step' and s.get('stuck')][:4]

    def seg_ws(g):
        ws = g.get('ws')
        if ws is None:
            return ''
        checks = [s for s in g['slides'] if s['kind'] == 'check']
        body = f'<p>{md(ws)}</p>' + g.get('ws_html', '')
        if any(s['kind'] in ('step', 'read') for s in g['slides']):
            body += steps_list(g['slides'])
        extra = stuck_box(stucks(g['slides'])) + check_box(checks, g.get('ws_write', True))
        return f'<section class="mission g-part"><div class="mhead"><div><div class="k">{e(g["name"].upper())}</div><h2>{e(g["label"])}</h2></div></div>{body}<div class="{"two" if checks and stucks(g["slides"]) else "one"}">{extra}</div></section>'

    def key_checks(items):
        return ''.join(f'<p><b>Check:</b> {e(c["question"])} <b>{e(end(c["choices"][c["answer"]]))}</b> {e(c["why"])}</p>' for c in items if c['kind'] == 'check')

    ws = ('<p class="g-intro">Follow along with the slides: each step there is a step here. Check the box when you see what <b>You should see</b> describes. '
          f'{e(w["ws_note"])}</p><div class="namerow"><span>Name</span><span>Date</span></div>')
    ws += '<section class="g-goal-box"><h2>Today’s goals</h2><p>Check each one at the end of class if you can do it.</p><ul class="g-ican-list">' + ''.join(
        f'<li><label><input type="checkbox"> <span>I can {md(g["short"][0].lower() + g["short"][1:])}.</span></label></li>' for g in goals) + '</ul></section>'
    ws += '<section class="g-words"><h2>Words we use today</h2><dl>' + ''.join(f'<dt>{e(a)}</dt><dd>{md(b)}</dd>' for a, b in w['words']) + '</dl></section>'
    ws += (f'<section class="mission g-part" id="ready"><div class="mhead"><div><div class="k">BEFORE WE START · MICROSOFT EDGE</div><h2>{e(r["title"])}</h2></div></div>'
           f'<p>{md(r["what"])}</p>{steps_list(r["steps"])}{stuck_box(stucks(r["steps"]))}</section>')
    answer = ('<p>Watch what learners do. Record Independent, With prompt or Needs practice. A spoken prompt is “With prompt”; using the worksheet alone counts as independent. '
              f'{e(w["answer_note"])}</p>')
    for g in w.get('before', ()):
        ws += seg_ws(g)
        if g.get('answer'):
            answer += f'<section><h2>{e(g["label"])}</h2><p>{e(g["answer"])}</p>{key_checks(g["slides"])}</section>'
    for k, p in enumerate(parts, 1):
        maps = [s for s in p['slides'] if s['kind'] == 'map']
        checks = [s for s in p['slides'] if s['kind'] == 'check']
        screen = '<div class="g-screen"><b>Know your screen:</b> ' + ' · '.join(md(x) for x in maps[0]['items']) + '</div>' if maps else ''
        name = w['apps'][p['app']]
        stuck = p.get('stuck') or stucks(p['slides'])
        ws += (f'<section class="mission g-part" id="m{n}{chr(64 + k)}"><div class="mhead"><div><div class="k">PART {k} OF {len(parts)} · {e(name.upper())}</div><h2>{e(p["title"])}</h2></div>'
               f'<div class="badges"><span class="do">GOAL{"S" if len(p["goals"]) > 1 else ""} {", ".join(str(g + 1) for g in p["goals"])}</span></div></div>'
               f'<div class="mission-ab"><div class="a"><small>POINT A · YOU START HERE</small>{md(p["start"])}</div><div class="arr" aria-hidden="true">→</div><div class="b"><small>POINT B · YOU’RE DONE WHEN</small>{md(p["finish"])}</div></div>'
               f'{p.get("ws_html", "")}{screen}{steps_list(p["slides"])}<div class="{"two" if stuck and checks else "one"}">{stuck_box(stuck)}{check_box(checks)}</div></section>')
        answer += (f'<section><h2>Part {k} · {e(name)}: {e(p["title"])}</h2>' + ''.join(
            f'<p><b>Goal {g + 1}</b> (test questions {goals[g]["items"]}): {md(goals[g]["text"])}</p>' for g in p['goals'])
            + f'<p><b>Look for:</b> {e(w["outcomes"][k - 1])}</p>' + key_checks(p['slides'])
            + ('<p><b>Common problems</b></p><ul>' + ''.join(f'<li><b>{md(a)}</b> {md(b)}</li>' for a, b in stuck) + '</ul>' if stuck else '') + '</section>')
    for g in w.get('after', ()):
        if g.get('before_wrap'):
            ws += seg_ws(g)
            answer += f'<section><h2>{e(g["label"])}</h2><p>{e(g.get("answer", ""))}</p>{key_checks(g["slides"])}</section>'
    ws += ('<section class="mission g-part" id="wrap"><div class="mhead"><div><div class="k">WRAP-UP</div><h2>Check your work</h2></div></div>'
           '<p><b>Done early?</b></p><ul>' + ''.join(f'<li>{md(x)}</li>' for x in w['early']['points']) + '</ul>'
           + (steps_list(wr['steps']) if wr['steps'] else '') + '<p><b>Show your instructor:</b></p><ul>' + ''.join(f'<li>{md(x)}</li>' for x in wr['show']) + '</ul>'
           + f'<div class="home"><b>TAKE IT HOME</b>{md(wr["home"])}</div></section>')
    for g in w.get('after', ()):
        if not g.get('before_wrap'):
            ws += seg_ws(g)
            answer += f'<section><h2>{e(g["label"])}</h2><p>{e(g.get("answer", ""))}</p>{key_checks(g["slides"])}</section>'
    answer += '<section><h2>End-of-class check</h2><ul>' + ''.join(f'<li>{md(x)}</li>' for x in wr['show']) + '</ul><p>Re-show only the missing step.</p></section>'
    (target / 'worksheet.html').write_text(page(n, 'Worksheet', ws, actions=actions))
    (target / 'answer-key.html').write_text(page(n, 'Answer and observation guide', answer, True, actions))

    # Lesson plan, run sheet and notes.
    table = '<table><thead><tr><th>Minutes</th><th>Slides</th><th>Segment</th></tr></thead><tbody>' + ''.join(
        f'<tr><td>{a}–{b} ({b - a} min)</td><td>{s}</td><td>{e(t)}</td></tr>' for a, b, t, s in schedule) + '</tbody></table>'
    bring = '<ul>' + ''.join(f'<li>{md(x)}</li>' for x in w['bring']) + '</ul>'
    quick = '<h2>Quick card</h2><dl class="quick-card">' + ''.join(f'<dt>{e(a)}</dt><dd>{md(b)}</dd>' for a, b in w['quick']) + '</dl>'
    plan = ('<h2>Objectives</h2><ul>' + ''.join(f'<li>{md(g["text"])} ({e(w["apps"][g["app"]])}; test questions {g["items"]})</li>' for g in goals) + '</ul>'
            '<h2>What you should be able to observe</h2><ul>' + ''.join(f'<li>{e(o)}</li>' for o in w['outcomes']) + '</ul>'
            '<h2>How this lesson runs</h2><p>You project the deck and the class does each step together, one or two actions per slide. Every step slide names the program at the top, gives the actions, and says what learners should see. The worksheet repeats every step, so anyone who falls behind can catch up. Wait for every screen to match before you move on. The minutes are a guide. If the room moves faster, use the extra round.</p>'
            f'<p>{e(w["plan_scope"])}</p><h2>Bring and set up</h2>{bring}<h2>120-minute plan</h2>{table}{quick}'
            '<h2>Instructor pages</h2><p><a href="answer-key.html">Answer and observation guide</a> · <a href="run-sheet.html">Run sheet</a> · <a href="instructor-notes.html">All slide notes</a></p>')
    (target / 'lesson-plan.html').write_text(page(n, 'Lesson plan', plan, True, actions))
    (target / 'run-sheet.html').write_text(page(n, 'Instructor run sheet', table + f'<h2>Before class</h2>{bring}<p><b>Keys:</b> arrows or Page Up / Page Down move · F full screen · N notes · B black screen · Z enlarges the picture · O shows all slides · number + Enter jumps to a slide.</p><p>Each press shows one more action, then what learners should see. Every step: show it, wait for every screen to match <b>You should see</b>, then move on.</p>', True, actions))
    notes = ''.join(f'<section><h2>Slide {i + 1}</h2>' + re.search(r'<aside class="notes">(.*?)</aside>', s, re.S).group(1).replace('<h2>', '<h3>').replace('</h2>', '</h3>') + '</section>' for i, s in enumerate(slides))
    (target / 'instructor-notes.html').write_text(page(n, 'Instructor notes', notes, True, actions))
    if w.get('home_sheet'):
        (target / 'home-sheet.html').write_text(page(n, 'Do yours at home', w['home_sheet'], actions=actions))
    return len(slides)

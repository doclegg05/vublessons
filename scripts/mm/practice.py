"""The two on-screen practice forms. Ruth's made-up answers only; nothing is saved, sent or valid."""
import html

import official as O
import ruth as R

BASE = '/courses/money-management'
WARN = 'PRACTICE FORM. NOT VALID. DO NOT SIGN.'
WISHES = 'Organ donation: yes. Funeral: a short service at Sample Funeral Home.'
MAY_RECOVER = 'If doctors think I may get better, try a breathing machine for a short time. Then ask Karen.'
SPECIAL = 'My agent will not be paid for time, but may be paid back for costs. Every three months, my agent will give my daughter, Karen, a list of money in and money out.'


def e(t):
    return html.escape(str(t), quote=True)


def official(*paras, after=''):
    return '<div class="official"><h3>On the official form</h3>' + ''.join(f'<p>{e(p)}</p>' for p in paras) + after + '</div>'


def agent_signs():
    """The two blanks and their caption, the same as on the printable form."""
    gap = '<span class="gap" role="img" aria-label="blank"></span>'
    line, caption = O.AGENT_SIGNS.split(' ', 1)
    return f'<p class="fill">{gap}<span>{e(line.strip("_"))}</span>{gap}</p><p class="hint">{e(caption)}</p>'


def field(fid, label, fact, note='', area=False):
    say = f'<span class="fact"><b>Type:</b> {e(fact)}</span>' if fact else f'<span class="fact leave"><b>Leave blank.</b> {e(note)}</span>'
    box = f'<textarea id="{fid}" rows="3" autocomplete="off" spellcheck="false" data-fill="{int(bool(fact))}"></textarea>' if area else f'<input id="{fid}" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" data-fill="{int(bool(fact))}">'
    return f'<div class="field"><label for="{fid}">{e(label)}</label>{say}{box}</div>'


def locked(label, value, note='Locked. Nothing is signed on a practice form.'):
    return f'<div class="field locked"><span class="lab">{e(label)}</span><span class="lockbox">{e(value)}</span><span class="fact leave">{e(note)}</span></div>'


def choice(name, legend, options, pick):
    rows = ''.join(f'<label class="pick"><input type="radio" name="{name}" value="{i}" autocomplete="off"><span>{e(o)}</span></label>' for i, o in enumerate(options))
    return f'<fieldset data-choice="1"><legend>{e(legend)}</legend><span class="fact"><b>Choose:</b> {e(pick)}</span>{rows}</fieldset>'


def person(prefix, who, p):
    return field(prefix + '-name', f'{who}: name', p['name']) + field(prefix + '-address', f'{who}: address', f"{p['street']}, {p['city']}") + field(prefix + '-phone', f'{who}: area code and phone', p['phone'])


def initials(prefix, items, marked):
    out = '<ul class="initials">'
    for i, t in enumerate(items, 1):
        on = t in marked
        out += f'<li><input id="{prefix}{i}" type="text" maxlength="4" autocomplete="off" spellcheck="false" data-fill="{int(on)}"><label for="{prefix}{i}">{e(t)}{" <b>(Type RD here)</b>" if on else ""}</label></li>'
    return out + '</ul>'


NOT_ADVICE = '<p class="note">This is Ruth’s choice, made up for practice. It is not advice about what you should choose.</p>'

MEDICAL = [
    ('Who decides', 'Ruth names one person to speak for her, and one backup.',
     official('I, (name and address) ' + O.APPOINT) + field('m-principal', 'I (your name and address)', f'{R.NAME}, {R.STREET}, {R.CITY}') + person('m-rep', 'Representative', R.KAREN) + official(O.SUCCESSOR + ' …') + person('m-suc', 'Successor representative', R.DAVID)
     + '<div class="plain"><h3>In plain words</h3><p>Karen can see Ruth’s medical records and speak with her doctors. She can say yes or no to treatment, but only when Ruth cannot. She must follow what Ruth writes on this form.</p></div>' + official(O.AUTHORITY)),
    ('The registry', 'West Virginia keeps a computer registry of these forms. Joining is a choice.',
     official(O.OPT_IN) + choice('m-optin', 'WV e-Directive Registry', [O.m('YES, I OPT IN'), O.m('NO, I DON’T OPT IN')], 'YES, I OPT IN') + NOT_ADVICE),
    ('About Ruth', 'This part tells the hospital whose form it is.',
     field('m-name', 'Full name (last, first, middle)', R.FULL) + field('m-address', 'Address', R.STREET) + field('m-city', 'City, state, ZIP', R.CITY) + field('m-born', 'Date of birth (mm/dd/yyyy)', R.BORN)
     + locked('Last 4 digits of Social Security number', '0 0 0 0', 'Locked. Never type a real number here.') + choice('m-sex', 'Sex', ['M', 'F'], 'F')),
    ('In a terminal condition', 'This part is already printed on the form. There is no box to fill in.',
     '<div class="plain"><h3>In plain words</h3><p>It applies only when Ruth is dying, a doctor who examined her has said so, and she cannot speak for herself.</p><p>Signing the form <b>refuses</b> CPR, a breathing machine, dialysis and tube feeding at that point. She still gets medicine for pain, care for comfort, and food and drink by mouth if she wants it.</p></div>'
     + official(*O.TERMINAL) + '<p class="note"><b>Not what you want?</b> Do not sign this form. The Medical Power of Attorney form names a person without this printed refusal. Talk with your doctor about your wishes.</p>'),
    ('Other wishes', 'A place to add wishes in your own words. It can stay blank.',
     official(*O.OTHER) + field('m-other', 'Section 2: special directives or limits', WISHES, area=True) + NOT_ADVICE),
    ('Not in a terminal condition', 'This part is for a serious illness or injury that Ruth might recover from.',
     official(O.NOT_TERMINAL) + field('m-not', 'Section 3: special directives or limits', MAY_RECOVER, area=True) + NOT_ADVICE),
    ('Statements and signatures', 'Read this part. Everything here is locked on the practice form.',
     '<div class="plain"><h3>In plain words</h3><p>Ruth wants her family, doctors and courts to follow the choices Karen makes for her. The form works only while Ruth cannot decide for herself.</p></div>' + official(O.BELIEF, O.BINDING, O.INCAPACITY) + locked('Signature of the principal, and date', 'Not signed') + official(O.WITNESS) + locked('Witness 1, and date', 'Not signed') + locked('Witness 2, and date', 'Not signed') + locked('Notary public', 'Not notarized', 'Locked. On the real form, a notary completes this part.')),
]

FINANCIAL = [
    ('Read this first', 'The form starts with a warning to the person signing. Read it slowly.',
     '<div class="plain"><h3>In plain words</h3><p>The <b>principal</b> is the person signing. The <b>agent</b> is the person who gets the power.</p><p>The agent can act <b>right away</b>, even while Ruth is well. The agent can be paid unless the form says no. It does not cover health care.</p></div>' + official(*O.IMPORTANT)),
    ('Choose an agent', 'Ruth names one person to handle money, and a backup.',
     field('f-principal', 'I (name of principal)', R.NAME) + person('f-agent', 'Agent', R.DAVID) + person('f-suc', 'Successor agent', R.KAREN) + field('f-second', 'Second successor agent', '', 'Ruth has no third person. Blank is fine.')),
    ('General authority', 'Here Ruth says which money jobs David may do.',
     official(O.GENERAL, O.GENERAL_HOW) + initials('f-g', O.SUBJECTS, {'All Preceding Subjects'}) + NOT_ADVICE + '<p class="note">Want to give less? A person can initial only the lines they choose, such as banks and taxes.</p>'),
    ('Specific authority', 'These powers can give away property or change who gets it. Ruth leaves every line blank.',
     '<p class="stop"><b>Stop and think.</b> Misuse often starts here. Initial a line only if you understand it and want it. Ask an attorney if you are not sure.</p>' + official(O.SPECIFIC, O.CAUTION) + initials('f-s', O.POWERS, set())),
    ('Limits and special instructions', 'Ruth can add rules in her own words.',
     official(O.LIMIT) + field('f-special', 'Special instructions', SPECIAL, area=True) + NOT_ADVICE),
    ('When it starts, and how long it lasts', 'Read this part. The two optional lines stay blank.',
     '<div class="plain"><h3>In plain words</h3><p>It starts the day it is signed. <b>Durable</b> means it still works if Ruth can no longer decide for herself. It ends when she dies, or when she cancels it.</p></div>' + official(O.EFFECTIVE, O.NOMINATE) + field('f-cons', 'Nominee for my estate (optional)', '', 'Ruth can ask an attorney about this one.') + field('f-guard', 'Nominee for my person (optional)', '', 'Ruth can ask an attorney about this one.') + official(O.RELIANCE)),
    ('Signature and notary', 'Everything here is locked on the practice form.',
     locked('Your signature, and date', 'Not signed') + locked('Your name, address and phone', f'{R.NAME}, {R.STREET}, {R.CITY}, {R.PHONE}', 'Filled in for you.') + locked('Notary public', 'Not notarized', 'Locked. On the real form, a notary watches the signing and completes this part.')
     + '<p class="note">The West Virginia form has a place for a notary. It has no lines for witnesses.</p>'),
    ('What the agent promises', 'These pages are for David. Give the agent a copy to read.',
     '<div class="plain"><h3>In plain words</h3><p>Do what Ruth would want. Keep her money apart from yours. Write down every dollar in and out. Stop when she dies or cancels the form. An agent who breaks the rules may have to pay for the harm.</p></div>' + official(O.DUTIES_INTRO, *O.DUTIES, after=agent_signs()) + official(O.DUTIES_MORE_INTRO, *O.DUTIES_MORE) + official(O.ENDS_INTRO, *O.ENDS) + official(*O.LIABILITY)),
]

DONE = {
    'medical': ('<p>You filled in the practice medical form. It has no legal force.</p><p class="tally" role="status"></p><h3>The real form is different in three ways</h3><ul><li>You write your own choices, or choose no form at all.</li><li>You sign and date it in front of <b>two witnesses</b>.</li><li>You and the witnesses sign in front of a <b>notary</b>.</li></ul>'),
    'financial': ('<p>You filled in the practice financial form. It has no legal force.</p><p class="tally" role="status"></p><h3>The real form is different</h3><ul><li>You choose your own agent and powers, or choose no form at all.</li><li>You sign and date it in front of a <b>notary</b>.</li><li>Your bank may ask to see it or use its own form. Ask before you need it.</li></ul>'),
}


def page(kind, title, source, sections):
    total = len(sections) + 1
    body = ''
    for i, (name, lead, inner) in enumerate(sections, 1):
        body += f'<section class="part" id="part-{i}" aria-labelledby="h-{i}"><p class="count">Section {i} of {total}</p><h2 id="h-{i}" tabindex="-1">{e(name)}</h2><p class="lead">{e(lead)}</p>{inner}</section>'
    body += (f'<section class="part finish" id="part-{total}" aria-labelledby="h-{total}"><p class="count">Section {total} of {total}</p><h2 id="h-{total}" tabindex="-1">Finished</h2>{DONE[kind]}'
             '<p class="no-print"><button type="button" class="main" data-print>Print the practice form</button></p><p class="no-print">Printing is optional. Every page says it is a practice form.</p></section>')
    jumps = ''.join(f'<option value="{i}">{i}. {e(s[0])}</option>' for i, s in enumerate(sections, 1)) + f'<option value="{total}">{total}. Finished</option>'
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{e(title)} · Money Management · VUB</title>'
            f'<link rel="stylesheet" href="/shared/brand.css"><link rel="stylesheet" href="{BASE}/practice/practice-form.css"></head><body data-form="{kind}">'
            f'<a class="skip" href="#form">Skip to the form</a><p class="warnbar"><strong>{WARN}</strong></p>'
            f'<header class="top no-print"><a href="{BASE}/index.html">Course home</a><button type="button" data-restart>Start over</button></header>'
            f'<main id="form" tabindex="-1"><table role="presentation" class="sheet"><thead><tr><td>{WARN}</td></tr></thead><tbody><tr><td>'
            f'<h1>{e(title)}</h1><p class="intro">Everything here is about Ruth Dawson, who is not a real person. <b>Do not type anything about yourself.</b> Nothing you type is saved or sent.</p><p class="source">{source}</p>'
            f'<nav class="jump no-print" aria-label="Form sections"><label for="jump">Go to</label><select id="jump">{jumps}</select></nav>'
            f'{body}<nav class="moves no-print" aria-label="Move through the form"><button type="button" data-back>Back</button><button type="button" class="main" data-next>Next section</button></nav>'
            f'</td></tr></tbody></table></main><script src="{BASE}/practice/practice-form.js"></script><script src="/shared/text-size.js"></script></body></html>')


def build(course):
    out = course / 'practice'
    out.mkdir(exist_ok=True)
    (out / 'medical-form.html').write_text(page('medical', 'Practice medical form', f'Follows the Combined Medical Power of Attorney and Living Will from the WV Center for End-of-Life Care, revised June 2022. Checked {O.CHECKED}. The sections follow the order of the official form, with plain-word notes added.', MEDICAL))
    (out / 'financial-form.html').write_text(page('financial', 'Practice financial form', f'Follows the statutory form power of attorney in West Virginia Code 39B-3-101. Checked {O.CHECKED}. Plain-word notes are added.', FINANCIAL))

"""Course home, syllabus, instructor guide, handouts, blank financial form, tests and Week 7."""
import re

import guided
import office
import official as O
from guided import BASE, e, md
from kit import TITLES

FORMS_SITE = 'https://wvendoflife.org'
PDF = {
    'combined': (f'{FORMS_SITE}/media/1321/2022-new-comb-faq-rev.pdf', 'Combined Medical Power of Attorney and Living Will'),
    'mpoa': (f'{FORMS_SITE}/media/1316/2022-new-mpoa-faq-rev.pdf', 'Medical Power of Attorney'),
    'lw': (f'{FORMS_SITE}/media/1314/2022-new-lw-faq-rev.pdf', 'Living Will'),
    'optin': (f'{FORMS_SITE}/media/1320/wv-e-directive-registry-sign-up-opt-in-form-2026.pdf', 'Registry sign-up form, for older forms with no opt-in box'),
    'revoke': (f'{FORMS_SITE}/media/1318/revocation-form-2026.pdf', 'Form to cancel a medical form'),
}
TOPICS = {
    1: 'Record a month of money in and out, sort it into groups, and find what is left.',
    2: 'Plan a month, set money aside for yearly bills, and handle a surprise.',
    3: 'List accounts, bills, papers and people so family can help.',
    4: 'Compare the West Virginia medical forms and practice filling one in.',
    5: 'Choose a money agent safely, practice the form, and get ready to use the registry.',
    6: 'Plan the first days, build a family binder, review, and sign if you are ready.',
    7: 'Take the post-test and finish class papers. No lesson today.',
}
APPS_USED = {1: 'Excel', 2: 'Excel', 3: 'Word', 4: 'Practice form', 5: 'Practice form and Word', 6: 'Word', 7: 'Online test'}
HANDOUTS = [
    ('compare-medical-forms', 'Compare the medical forms', 'Week 4'), ('who-can-witness', 'Who can witness?', 'Weeks 4, 6 and 7'),
    ('where-to-get-this-signed', 'Where to get this signed', 'Week 6'), ('helpful-contacts', 'Helpful contacts', 'Weeks 3, 5 and 6'),
]


# ---------------------------------------------------------------- web pages (home, syllabus, instructor guide, Week 7)

def web(title, body, desc='', private=False, crumb=True, scripts=''):
    robots = '<meta name="robots" content="noindex">' if private else ''
    back = f'<a href="{BASE}/index.html">Course home</a>' if crumb else '<a href="/">All courses</a>'
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} · VUB Learning</title>'
            f'<meta name="description" content="{e(desc or title)}">{robots}<link rel="icon" href="/assets/favicon-32.png"><link rel="stylesheet" href="/shared/brand.css"><link rel="stylesheet" href="{BASE}/assets/course.css"></head>'
            f'<body><a class="skip" href="#main">Skip to content</a><header class="bar"><a class="brand" href="/"><img src="/assets/vub-seal-white.png" alt="" width="40" height="40"><span>VUB Learning</span></a><nav aria-label="Site">{back}</nav></header>'
            f'<main id="main" tabindex="-1">{body}</main><footer class="foot"><p>West Virginia Veterans Upward Bound. A TRIO program funded by the U.S. Department of Education.</p></footer>'
            f'{scripts}<script src="/shared/text-size.js"></script></body></html>')


def link(href, text, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<a href="{href}"{c}>{e(text)}</a>'


def week_card(n):
    w = f'{BASE}/weeks/week-{n:02}'
    if n == 7:
        links = link(f'{w}/index.html', 'Open test day', 'main')
    else:
        links = link(f'{w}/presentation.html', 'Lesson', 'main') + link(f'{w}/worksheet.html', 'Worksheet')
        if n in (4, 5):
            links += link(f'{BASE}/practice/{"medical" if n == 4 else "financial"}-form.html', 'Practice form')
        if n in office.FILES:
            links += f'<a href="{BASE}/files/{office.FILES[n][0]}" download>Starter file</a>'
        if n < 6:
            links += link(f'{w}/home-sheet.html', 'Do yours at home')
    return (f'<li class="week" id="week-{n}"><div class="num" aria-hidden="true">{n}</div><div><h3>Week {n} · {e(TITLES[n])}</h3><p>{e(TOPICS[n])}</p><p class="app">You will use: {e(APPS_USED[n])}</p><div class="links">{links}</div></div></li>')


def home():
    blanks = ''.join(f'<li><a href="{BASE}/files/{v[2]}" download>Blank {e(v[3].lower())}</a> <span>({"Excel" if v[4] == "excel" else "Word"})</span></li>' for v in office.FILES.values())
    sheets = ''.join(f'<li>{link(f"{BASE}/handouts/{s}.html", t)}</li>' for s, t, _ in HANDOUTS)
    forms = ''.join(f'<li><a href="{PDF[k][0]}">{e(PDF[k][1])}</a> <span>(PDF, WV Center for End-of-Life Care)</span></li>' for k in ('combined', 'mpoa', 'lw', 'optin', 'revoke'))
    body = f'''<section class="hero"><p class="kick">Seven weeks · hands-on</p><h1>Money Management</h1><p class="lead">Organize your money, your papers and your wishes, one step at a time.</p>
<div class="links"><a class="main" href="{BASE}/assessments/pre-test.html">Take the pre-test</a><a href="#weeks">Go to the weeks</a></div></section>
<section class="note" aria-labelledby="private"><h2 id="private">Your information stays yours</h2><p>In class, everyone works on Ruth Dawson, who is not a real person. Do your own budget, lists and forms at home. Do not type your own accounts, passwords or health choices on a class computer.</p></section>
<section aria-labelledby="weeks"><h2 id="weeks">The seven weeks</h2><ol class="weeks">{''.join(week_card(n) for n in range(1, 8))}</ol></section>
<section aria-labelledby="take"><h2 id="take">Take home</h2><div class="cols"><div><h3>Blank copies</h3><ul>{blanks}</ul></div><div><h3>Handouts</h3><ul>{sheets}</ul></div>
<div class="wide"><h3>Official blank forms</h3><p>These are real forms. Print them and fill them in at home. Do not sign until you are with your witnesses and a notary.</p><ul>{forms}<li>{link(f"{BASE}/forms/financial-power-of-attorney.html", "West Virginia Statutory Form Power of Attorney (money and property)")} <span>(prints from this site)</span></li></ul></div></div></section>
<section aria-labelledby="tests"><h2 id="tests">Tests and course papers</h2><div class="links">{link(f"{BASE}/assessments/pre-test.html", "Pre-test")}{link(f"{BASE}/assessments/post-test.html", "Post-test")}{link(f"{BASE}/syllabus.html", "Syllabus")}{link(f"{BASE}/instructor-guide.html", "Instructor guide")}</div></section>
<section class="note" aria-labelledby="fresh"><h2 id="fresh">Sharing this computer?</h2><p>This clears test answers, worksheet typing and lesson places from the last person. A test that is still waiting to send is kept.</p><button type="button" data-fresh>Start fresh on this computer</button><p role="status" data-fresh-status></p></section>'''
    script = '''<script>
document.querySelector('[data-fresh]').addEventListener('click', function () {
  var status = document.querySelector('[data-fresh-status]');
  try {
    Object.keys(localStorage).filter(function (k) { return k.indexOf('mmos:') === 0 && k !== 'mmos:outbox'; }).forEach(function (k) { localStorage.removeItem(k); });
    Object.keys(sessionStorage).filter(function (k) { return k.indexOf('mmos:') === 0 || k.indexOf('mm-mission-paper:') === 0; }).forEach(function (k) { sessionStorage.removeItem(k); });
    var places = JSON.parse(localStorage.getItem('vub:progress:v1') || '{}');
    if (places.mm) { delete places.mm; if (places._meta && places._meta.lastCourse === 'mm') places._meta = {}; localStorage.setItem('vub:progress:v1', JSON.stringify(places)); }
    status.textContent = localStorage.getItem('mmos:outbox') && localStorage.getItem('mmos:outbox') !== '[]' ? 'Done. One or more tests are still waiting to send. Open the test page while online to send them.' : 'Done. This computer is ready for the next person.';
  } catch (err) { status.textContent = 'This browser blocks saved data, so there is nothing to clear.'; }
});
</script>'''
    return web('Money Management', body, 'A seven-week, hands-on course: money basics, important papers, medical wishes and powers of attorney in West Virginia.', crumb=False, scripts=script)


def syllabus(domains):
    rows = ''.join(f'<tr><th scope="row">{n}</th><td>{e(TITLES[n])}</td><td>{e(TOPICS[n])}</td><td>{e(APPS_USED[n])}</td></tr>' for n in range(1, 8))
    tests = ''.join(f'<tr><th scope="row">{e(name)}</th><td>{count}</td></tr>' for name, count in domains)
    return web('Syllabus · Money Management', f'''<h1>Syllabus: Money Management</h1><p class="lead">A seven-week course for adults who want their money, papers and wishes in order. No experience with Excel or Word is needed.</p>
<h2>What you will be able to do</h2><ul><li>Track a month of money and see where it goes.</li><li>Build a budget that plans for yearly and surprise bills.</li><li>Make a page that tells family where everything is.</li><li>Compare the West Virginia living will, medical power of attorney and combined form.</li><li>Choose a money agent safely, and know when that power starts and ends.</li><li>Use the state registry for medical forms.</li><li>Give your family a plan for the first days after a death.</li></ul>
<h2>Week by week</h2><div class="scroll" tabindex="0" role="region" aria-label="Week by week"><table><thead><tr><th scope="col">Week</th><th scope="col">Title</th><th scope="col">What we do</th><th scope="col">We use</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>How class works</h2><p>The instructor shows a step on the big screen and everyone does the same step together. We all use the same made-up person, Ruth. The only solo work is the two tests.</p>
<h2>Your choices are private</h2><p>You may pass on any question or step out at any time. Nobody has to fill in or sign a form. Class time explains the forms. It is not medical or legal advice.</p>
<h2>Signing</h2><p>Signing is optional. If a notary is available, it happens at the end of Week 6. Week 7 has time for anyone who missed it. Bring your unsigned form and a government photo ID. VUB keeps no copy.</p>
<h2>Tests</h2><p>The pre-test and post-test have 20 questions each and cover the same topics. Neither one asks about your own money, health or forms.</p><table class="small"><thead><tr><th scope="col">Topic</th><th scope="col">Questions</th></tr></thead><tbody>{tests}</tbody></table>
<h2>What to bring</h2><ul><li>Reading glasses, if you use them</li><li>A folder for papers</li><li>A flash drive, if you want your own blank copies</li></ul>''')


def instructor():
    rows = ''
    for n in range(1, 7):
        w = f'{BASE}/weeks/week-{n:02}'
        fin = f'<a href="{BASE}/files/{office.FILES[n][1]}" download>Finished example</a>' if n in office.FILES else link(f'{BASE}/practice/medical-form.html', 'Practice form')
        rows += f'<tr><th scope="row">{n}. {e(TITLES[n])}</th><td>{link(f"{w}/lesson-plan.html", "Lesson plan")}<br>{link(f"{w}/run-sheet.html", "Run sheet")}</td><td>{link(f"{w}/instructor-notes.html", "Slide notes")}<br>{link(f"{w}/answer-key.html", "Answer guide")}</td><td>{fin}</td></tr>'
    rows += f'<tr><th scope="row">7. {e(TITLES[7])}</th><td>{link(f"{BASE}/weeks/week-07/run-sheet.html", "Run sheet")}</td><td>{link(f"{BASE}/assessments/post-test-answer-key.html", "Post-test key")}</td><td>{link(f"{BASE}/assessments/post-test-printable.html", "Paper post-test")}</td></tr>'
    a = f'{BASE}/assessments'
    hand = ''.join(f'<li>{link(f"{BASE}/handouts/{s}.html", t)}: {when}</li>' for s, t, when in HANDOUTS)
    return web('Instructor guide · Money Management', f'''<h1>Instructor guide: Money Management</h1><p class="lead">You show each step on the big screen. The class does the same step together.</p>
<h2>Every week</h2><div class="scroll" tabindex="0" role="region" aria-label="Instructor pages by week"><table><thead><tr><th scope="col">Week</th><th scope="col">Plan</th><th scope="col">Notes and answers</th><th scope="col">Example</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>Before Week 1</h2><ul><li>Read the official forms again, within two weeks of the first class. Compare the form dates with the list at the bottom of this page.</li><li>Print one set of all three blank medical forms and the blank financial form for each learner, plus two spare sets.</li><li>Copy the starter files to a flash drive, in case the internet is down.</li><li>Tell learners that Weeks 4 to 6 cover medical wishes and death. They may pass or step out.</li><li>Decide if a notary will come to Week 6 and Week 7, and ask two eligible witnesses for each day.</li></ul>
<h2>What to print</h2><ul>{hand}<li>Do yours at home sheets: Weeks 1 to 5</li></ul>
<h2>What you may and may not do</h2><div class="cols"><div><h3>You may</h3><ul><li>Explain what a form is for and read it aloud.</li><li>Point to a blank line.</li><li>Hand out the official forms and contacts.</li></ul></div><div><h3>Do not</h3><ul><li>Tell a learner which form to choose or what to write.</li><li>Fill in a learner’s form.</li><li>Keep, copy or scan a learner’s form.</li></ul></div></div><p>West Virginia Code 16-30-4 says a social service agency that gives out the state’s medical forms, with no separate charge, is not practicing law. That section covers the medical forms only.</p>
<h2>Shared computers</h2><p>At the end of each class, close Ruth’s files and the practice form. The practice form never saves anything. On the course page, <b>Start fresh on this computer</b> clears test answers. It keeps any test that is still waiting to send.</p>
<h2>Tests and results</h2><ul><li>{link(f"{a}/pre-test.html", "Online pre-test")} · {link(f"{a}/pre-test-printable.html", "Paper pre-test")} · {link(f"{a}/pre-test-answer-key.html", "Pre-test key")}</li><li>{link(f"{a}/post-test.html", "Online post-test")} · {link(f"{a}/post-test-printable.html", "Paper post-test")} · {link(f"{a}/post-test-answer-key.html", "Post-test key")}</li></ul><p>Each online test goes to Netlify Forms as <b>mm-pretest</b> or <b>mm-posttest</b>. If the internet drops, the test waits on that computer and sends the next time the test page opens. Have each learner save the results PDF to your flash drive as a backup. Send one trial test after the course goes live to confirm that you receive it.</p>
<h2>Signing setup: end of Week 6, make-up in Week 7</h2><ul><li>Set a table away from the class. One person at a time.</li><li><b>Medical form:</b> the signer, two eligible witnesses and a notary, all together.</li><li><b>Financial form:</b> the signer and a notary. The state form has no witness lines.</li><li>Each witness reads the statement on the form first. A classmate may witness only if they meet every rule and are willing.</li><li>Plan on witnesses other than the notary. We have not confirmed that one person may do both.</li><li>In Week 7, the test comes first. Sign away from anyone still testing.</li><li><b>No notary?</b> Skip signing. Give everyone the Where to get this signed sheet.</li></ul>
<h2>If you want to become a notary</h2><p>When checked on {O.CHECKED}, West Virginia listed a $52 fee, an online application through the Secretary of State and a five-year term, and we found no exam. Confirm this, and ask about a bond and supplies, before you apply. A notary cannot notarize for themselves, a spouse, or a paper they gain from. A notary cannot give legal advice.</p>
<h2>Check these again before each course</h2><ul><li>Medical forms: revised June 2022. Registry sign-up and cancel forms: 2026.</li><li>Registry fax, address and phone number on the cover sheet.</li><li>Financial form: West Virginia Code 39B-3-101.</li><li>Death certificate price, and the phone numbers on Helpful contacts.</li><li>The abuse and neglect line, 800-352-6513. Call it and ask if it still takes reports about adults. The state page lists it for children only. A WVU page lists it for adults too.</li><li>Legal aid: who qualifies, and whether they help with these forms.</li></ul><p>All were last checked {O.CHECKED}.</p>''', private=True)


def week7():
    return web('Week 7 · Test day · Money Management', f'''<h1>Week 7 · Test day</h1><p class="lead">No lesson today. Take the test, finish your class papers, and you are done.</p>
<ol class="plain"><li><h2>Take the post-test</h2><p>20 questions. Work on your own. You can go back and change answers before you submit.</p><p>When you submit, your name, your answers and your score go to Britt.</p><div class="links"><a class="main" href="{BASE}/assessments/post-test.html">Take the post-test</a></div></li>
<li><h2>Save your results</h2><p>Follow the steps on the results page. Raise your hand if you want help.</p></li>
<li><h2>Finish your class papers</h2><p>Britt will tell you which ones you still need.</p></li>
<li><h2>Sign a form, if you want to</h2><p>This is for anyone who missed signing last week, if a notary is here. Bring your unsigned form and a government photo ID. It happens away from people who are testing.</p><p>{link(f"{BASE}/handouts/where-to-get-this-signed.html", "Not signing here? See where to get it signed")}</p></li></ol>
<h2>Take these home</h2><p>{link(f"{BASE}/index.html#take", "Blank copies, handouts and official forms")}</p>''', 'Post-test, final class papers and make-up signing.')


# ---------------------------------------------------------------- printed pages

def paper(title, body, private=False, sub=''):
    html = guided.page(7, title, body, private)
    html = html.replace('<div><dt>Week</dt><dd>7 of 7</dd></div>', f'<div><dt>Checked</dt><dd>{O.CHECKED}</dd></div>' if not sub else f'<div><dt>Week</dt><dd>{sub}</dd></div>')
    html = html.replace('<body class="mission-paper guided-paper"', '<body class="mission-paper guided-paper one-sheet"')
    return html.replace(f'<h1>Week 7 · {e(title)}</h1>', f'<h1>{e(title)}</h1>').replace(f'<title>Week 7 · {e(title)}', f'<title>{e(title)}')


def tick(items):
    return '<ul class="g-tick">' + ''.join(f'<li>{md(x)}</li>' for x in items) + '</ul>'


def handouts():
    def row(h, *cells):
        return f'<tr><th scope="row">{e(h)}</th>' + ''.join(f'<td>{md(c)}</td>' for c in cells) + '</tr>'
    compare = ('<p class="g-intro">There are three West Virginia medical forms. You can also choose none of them.</p><table><thead><tr><th scope="col">Question</th><th scope="col">Living will</th><th scope="col">Medical power of attorney</th><th scope="col">Combined form</th></tr></thead><tbody>'
               + row('Names a person to decide', 'No', 'Yes', 'Yes')
               + row('Has printed wording that refuses some treatment', 'Yes', 'No', 'Yes')
               + row('When it works', 'You are dying and [cannot decide].', 'You [cannot decide].', 'You [cannot decide]. The living will part also needs you to be dying.')
               + row('Room for your own wishes', 'Yes', 'Yes', 'Yes') + row('Who signs', 'You, two witnesses, notary', 'You, two witnesses, notary', 'You, two witnesses, notary')
               + row('Can go in the state registry', 'Yes, if you opt in', 'Yes, if you opt in', 'Yes, if you opt in')
               + '</tbody></table><h2>The printed wording refuses these when you are dying and cannot speak</h2>' + '<ul><li>CPR</li><li>A breathing machine</li><li>Dialysis</li><li>Food and fluids by tube or IV</li></ul>'
               + '<p>You would still get pain medicine, comfort care, and food and drink by mouth if you want it.</p><h2>Good to know</h2><ul><li>While you can decide, you decide.</li><li>Your representative must follow what you write.</li><li>You do not need a lawyer to fill one in. You can ask one.</li><li>These forms do not cover money. That is a separate form.</li><li>VA patients can ask their VA clinic about VA Form 10-0137.</li></ul><p>Questions: WV Center for End-of-Life Care, 304-293-0695 or wvendoflife.org</p>')
    people = ['Karen, Ruth’s daughter', 'Mr. Lee, a neighbor', 'Dr. Sample, her doctor', 'Tom’s brother (Ruth’s brother-in-law)', 'A classmate from this course', 'A friend named in her will', 'Her 17-year-old helper', 'David, her backup']
    witness = ('<p class="g-intro">A medical form needs [two] witnesses and a notary. The financial form has a place for a notary only.</p>'.replace('[two]', '<b>two</b>') + '<h2>A witness must be 18 or older and must not be…</h2>'
               + '<ul>' + ''.join(f'<li>{x}</li>' for x in ['related to you by blood or marriage', 'named in your will, or due part of your estate', 'directly responsible for paying for your medical care', 'your attending doctor', 'your representative or backup representative', 'the person who signed the form for you']) + '</ul>'
               + f'<h2>The words on the form</h2><p class="g-screen">{e(O.WITNESS)}</p><h2>Practice: who can witness for Ruth?</h2><table><thead><tr><th scope="col">Person</th><th scope="col">Yes or no?</th><th scope="col">Why?</th></tr></thead><tbody>'
               + ''.join(f'<tr><th scope="row">{e(p)}</th><td></td><td></td></tr>' for p in people) + '</tbody></table>')
    signed = ('<p class="g-intro">Take your finished form home. Leave it <b>unsigned and undated</b> until everyone is with you.</p><h2>1. Call first</h2><p>Try your bank, a library, a shipping store, a county office or a law office. Ask:</p>'
              + tick(['“Do you have a notary? What days and times?”', '“Do you notarize powers of attorney and living wills?” Some places do not.', '“What does it cost?”', '“May I bring my own two witnesses?”', '“What ID do you accept?”'])
              + '<h2>2. Gather your people</h2>' + tick(['Medical form: two witnesses who meet the rules on the Who can witness? sheet', 'Financial form: you and the notary'])
              + '<h2>3. Bring</h2>' + tick(['The whole form, every page, not signed', 'A current government photo ID for each person who signs', 'A black or blue pen', 'Reading glasses'])
              + '<h2>4. At the table</h2>' + tick(['Sign and date in front of the witnesses and the notary.', 'Check that every signature, date and stamp is there before you leave.'])
              + '<h2>5. Afterward</h2>' + tick(['Keep the original where it is easy to find.', 'Medical form: give copies to your representative, backup and doctor.', 'Opted in? Fax or mail a copy to the registry with your cover sheet.', 'Financial form: give copies to your agent and backup. Ask your bank what it needs.']))
    contacts_rows = [(a, b, c) for a, b, c in CONTACTS]
    contacts = ('<p class="g-intro">Call before you go. Numbers and prices can change.</p><table><thead><tr><th scope="col">Who</th><th scope="col">Phone</th><th scope="col">What they help with</th></tr></thead><tbody>'
                + ''.join(f'<tr><th scope="row">{e(a)}</th><td class="g-phone">{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in contacts_rows)
                + '</tbody></table><h2>When you call legal aid, ask</h2>' + tick(['“Do you help with wills, powers of attorney or medical forms?”', '“Do I qualify?”', '“What papers should I have ready?”']))
    return {'compare-medical-forms': compare, 'who-can-witness': witness, 'where-to-get-this-signed': signed, 'helpful-contacts': contacts}


CONTACTS = [
    ('WV Center for End-of-Life Care and e-Directive Registry', '304-293-0695', 'Medical forms, and sending a form to the registry. Website: wvendoflife.org'),
    ('WV Senior Legal Aid', '800-229-5068', 'Free legal help for West Virginians 60 and older. The senior must call.'),
    ('Legal Aid of West Virginia', '866-255-4370', 'Free legal help, mostly for people with low income.'),
    ('Social Security', '800-772-1213', 'Report a death by phone or in person. Ask about payments and survivor benefits.'),
    ('VA benefits', '800-827-1000', 'Burial and survivor benefits for families of veterans.'),
    ('VA National Cemetery Scheduling Office', '800-535-1117', 'Burial in a VA national cemetery.'),
    ('WV abuse and neglect reporting line', '800-352-6513', 'Report that a vulnerable adult is being hurt, neglected or used for money. In danger now? Call 911.'),
    ('WV Vital Registration Office', 'By mail, in person or online', 'Certified death certificates. 350 Capitol Street, Room 165, Charleston, WV 25301.'),
]


def statutory_form():
    """The blank financial form, line by line from the saved text of the statute."""
    lines = (O.LAW / 'wv-code-39B-3-101.txt').read_text().splitlines()
    lines = lines[lines.index('State of West Virginia'):]
    out = f'<p class="state">{e(lines[0])}</p><h1>{e(lines[1])}</h1>'
    hints = {'(Name of Principal)', '(Date)', 'Signature of Notary', '(Principal’s Name) (Your Signature) as Agent'}
    for t in lines[2:]:
        letters = re.sub(r'[^A-Za-z]', '', t)
        if t.startswith('(___) '):
            out += f'<p class="init"><span class="ibox" role="img" aria-label="Space for initials"></span>{e(t[6:])}</p>'
        elif set(t) == {'_'}:
            out += '<p class="rule" role="img" aria-label="Blank line"></p>' * (4 if len(t) > 200 else 1)
        elif '___' in t:
            parts = [p for p in re.split(r'(_{3,})', t) if p]
            out += '<p class="fill">' + ''.join('<span class="gap" role="img" aria-label="blank"></span>' if set(p) == {'_'} else f'<span>{e(p.strip())}</span>' for p in parts) + '</p>'
        elif t in hints:
            out += f'<p class="hint">{e(t)}</p>'
        elif letters.isupper() and len(t) < 90:
            out += f'<h2{" class=agent" if t == "IMPORTANT INFORMATION FOR AGENT" else ""}>{e(t)}</h2>'
        elif t in ('Agent’s Duties', 'Termination of Agent’s Authority', 'Liability of Agent'):
            out += f'<h3>{e(t)}</h3>'
        else:
            out += f'<p>{e(t)}</p>'
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Statutory Form Power of Attorney · West Virginia</title>'
            f'<link rel="stylesheet" href="/shared/brand.css"><link rel="stylesheet" href="{BASE}/forms/form.css"></head><body><div class="tell no-print"><p><b>This is a real, blank form.</b> Print it and fill it in by hand at home. Do not sign or date it until you are with a notary. If you have questions, ask an attorney or legal aid first.</p>'
            f'<div><button type="button" onclick="print()">Print the blank form</button> <a href="{BASE}/index.html">Course home</a> <a href="{BASE}/practice/financial-form.html">Practice form</a></div></div>'
            f'<main>{out}</main><footer>Wording: West Virginia Code 39B-3-101, read {O.CHECKED}.</footer><script src="/shared/text-size.js"></script></body></html>')


def week7_run_sheet():
    order = [('First', 'Post-test', 'Everyone starts together. Learners work alone. Help with the computer, not the answers. Paper copies are ready if the internet is down.'),
             ('As each person finishes', 'Results', 'Help them save the results PDF to your flash drive and print it if they want it. Then use Start fresh on this computer.'),
             ('Next', 'Class papers', 'Final class papers for each person: sign-in, evaluation and anything VUB still needs.'),
             ('After testing, or in another room', 'Make-up signing', 'Only for people who missed Week 6 and want to sign, and only if a notary is here. Two eligible witnesses for a medical form.'),
             ('Last', 'Goodbye', 'Compare pre-test and post-test scores with each person in private. Hand out any blank copies they still want.')]
    return ('<p class="g-intro">No lecture and no slides today.</p><table><thead><tr><th scope="col">When</th><th scope="col">What</th><th scope="col">How</th></tr></thead><tbody>' + ''.join(f'<tr><td>{e(a)}</td><th scope="row">{e(b)}</th><td>{e(c)}</td></tr>' for a, b, c in order)
            + '</tbody></table><h2>Before class</h2>' + tick(['Open the post-test on one computer and check that it loads.', 'Print two paper post-tests and the answer key.', 'Flash drive for results', 'Final class papers', 'If signing: notary, two witnesses, black pens, spare forms and cover sheets', 'Bring each person’s pre-test score'])
            + '<h2>Before you leave</h2>' + tick(['Every test arrived, or is saved on the flash drive.', 'No learner’s form is on a table, printer or copier.', 'Each results PDF is deleted from the Downloads folder.', 'Every computer is cleared with Start fresh on this computer.']))


def test_pages(target):
    os_ = f'{BASE}/os'
    for form, label in (('pre', 'Pre-Test'), ('post', 'Post-Test')):
        head = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><link rel="icon" href="/assets/favicon-32.png"><link rel="stylesheet" href="{os_}/fonts.css"><link rel="stylesheet" href="{os_}/paper.css">'
        fields = ''.join(f'<input name="{x}">' for x in ('bot-field', 'record-id', 'student', 'form', 'started', 'submitted', 'score', 'domains', 'answers'))
        scripts = ''.join(f'<script src="{os_}/{x}.js"></script>' for x in ('items', 'grade', 'paper', 'vendor/pdf-lib.min', 'vendor/fontkit.umd.min', 'pdf', 'test'))
        (target / f'{form}-test.html').write_text(
            head + f'<link rel="stylesheet" href="{os_}/test.css"><title>{label} · Money Management · VUB Learning</title></head><body class="mm-test-page"><a class="skip" href="#main">Skip to the test</a>'
            '<div class="vub-appbar test-textsize"><span class="vub-textsize" role="group" aria-label="Text size"><button type="button" data-vub-textsize-minus aria-label="Decrease text size">A−</button><button type="button" data-vub-textsize-plus aria-label="Increase text size">A+</button></span></div>'
            f'<div data-mm-test data-form="{form}"></div>\n<!-- Registers the form with Netlify at deploy time; the script posts the same fields. -->\n<form name="mm-{form}test" data-netlify="true" netlify-honeypot="bot-field" hidden><input type="hidden" name="form-name" value="mm-{form}test">{fields}</form>\n'
            f'<noscript><p>This test needs JavaScript. Ask Britt for the paper copy.</p></noscript>{scripts}<script src="/shared/text-size.js"></script></body></html>')
        for kind, name, extra in (('printable', 'printable', ''), ('key', 'answer-key', '<meta name="robots" content="noindex">')):
            title = f'{label} {"Printable" if kind == "printable" else "Answer Key"} · Money Management'
            (target / f'{form}-test-{name}.html').write_text(
                head + f'{extra}<title>{title}</title></head><body><div class="no-print paper-actions"><button type="button" onclick="print()">Print</button> <a href="{BASE}/index.html">Course home</a></div><main class="paper-doc" data-mm-doc="{kind}" data-form="{form}"></main>'
                + ''.join(f'<script src="{os_}/{x}.js"></script>' for x in ('items', 'paper', 'keys')) + '<script src="/shared/text-size.js"></script></body></html>')


def build(course):
    for d in ('handouts', 'forms', 'assessments', 'weeks/week-07'):
        (course / d).mkdir(parents=True, exist_ok=True)
    src = (course / 'os' / 'items.js').read_text()
    names = dict(re.findall(r"\{ id: '(\w+)', name: '([^']+)' \}", src))
    counts = dict(zip(names, (3, 3, 3, 5, 4, 2)))
    (course / 'index.html').write_text(home())
    (course / 'syllabus.html').write_text(syllabus([(names[k], counts[k]) for k in names]))
    (course / 'instructor-guide.html').write_text(instructor())
    (course / 'weeks/week-07/index.html').write_text(week7())
    (course / 'weeks/week-07/run-sheet.html').write_text(paper('Week 7 run sheet: test day', week7_run_sheet(), True, '7 of 7'))
    bodies = handouts()
    for slug, title, _ in HANDOUTS:
        (course / 'handouts' / f'{slug}.html').write_text(paper(title, bodies[slug]))
    (course / 'forms' / 'financial-power-of-attorney.html').write_text(statutory_form())
    test_pages(course / 'assessments')
    print('Home, syllabus, instructor guide, Week 7, handouts, blank form and tests built')

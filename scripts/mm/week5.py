"""Week 5: choose an agent safely, practice the financial form, then prepare the registry cover sheet."""
import official as O
import practice as P
import ruth as R
from kit import APPS, PASS, check, close_practice, open_practice, open_starter, read, ready, save_and_close, step, tell
from office import COVER_LINES

KAREN, DAVID = R.KAREN, R.DAVID
COVER = [[k, v] for k, v in COVER_LINES]


def form(section, title, rows, targets, button='Next section'):
    return ('practice', dict(section=f'Section {section} of 9', title=title, rows=rows, targets=targets, form='financial', button=button))


def cover(done, targets):
    """The cover sheet table. done: which lines are filled in."""
    return ('word_table', dict(heading='Fax or mail cover sheet', head=[], rows=[[k, v if k in done else ''] for k, v in COVER], doc='Registry cover sheet', targets=targets))


WEEK = dict(
    title='Money decisions and the registry', apps=APPS, example_app='form', open_minutes=10, ready_minutes=5, wrap_minutes=12, minutes=[18, 25, 24, 26],
    hero='Choose who can handle your money, and use the state registry.',
    scene=dict(head='Ruth’s other question', lines=['Ruth is in the hospital for a month.', 'Rent is due by check.', 'Karen can talk to the doctors. Who can talk to the bank?']),
    hero_notes='Last week’s form covers health care only. It does not let anyone pay a bill. That is what this week is about.',
    warm='What makes you trust someone with money?',
    warm_notes='Keep it general: honest, organized, answers the phone. No names or family stories needed. ' + PASS,
    goals=[
        dict(app='paper', short='Choose a money agent safely', text='Say what an agent can do, and name three ways to lower the risk of misuse.', items='15'),
        dict(app='form', short='Fill in a practice financial form', text='Fill in the practice financial form and say why some lines should stay blank.', items='16'),
        dict(app='form', short='Say when it starts and stops', text='Tell when a financial power of attorney starts, what durable means, and when it ends.', items='17'),
        dict(app='word', short='Send a form to the registry', text='Prepare a cover sheet and tell which form goes to the state registry, and how.', items='18'),
    ],
    goals_foot='You may pass, or choose no form at all.',
    goals_notes='Read each goal aloud. Money and family can be a sore subject. Nobody has to share.',
    outcomes=[
        'Each learner can say what an agent does and name three ways to lower the risk of misuse.',
        'Each learner completes Sections 1 to 4 of the practice form and leaves the specific powers blank.',
        'Each learner completes Sections 5 to 8 and can say when the form starts and when it ends.',
        'Each learner saves a complete practice cover sheet and can say which form goes to the registry.',
    ],
    ready=ready(5), before=[], after=[],
    parts=[
        dict(app='paper', jump='Choose an agent', goals=[0], title='Choose an agent safely',
             what='A [financial power of attorney] lets another person handle your money and property.', make_label='You will use', make='your worksheet and the blank financial form.',
             start='A form that gives someone real power.', finish='Three ways to stay safe, in your own words.',
             slides=[
                 tell('Two forms. Two different jobs.', ['[Medical power of attorney]: health care only. It waits until you cannot decide.', '[Financial power of attorney]: money and property only. It can start the day you sign.', 'You may name the same person on both, or two people.'],
                      'Ruth named Karen for health care because Karen lives close. She names David for money because he is good with paperwork.'),
                 tell('What could an agent do?', ['Pay bills, use your bank account and sort out insurance.', 'File taxes and deal with benefits offices.', 'Sell property, if the form gives that power.', 'All of it [while you are still well], unless the form says otherwise.'],
                      'Pause on the last point. It surprises people. Some agencies, such as Social Security and VA, have their own rules and forms for who can manage benefits. Tell learners to ask them.'),
                 tell('Most agents are honest. Some are not.', ['Money moved to the agent’s own account.', 'Bills not paid, and no clear answers.', 'Pressure to sign today, or to sign alone.', 'New “friends” who offer to help.'],
                      'These are warning signs, not proof. If someone tells you about abuse, listen and share the helpful contacts sheet. West Virginia takes reports of abuse, neglect and financial exploitation. The line is on the contacts sheet. In danger now, call 911.'),
                 step('Write three ways to stay safe', ['Look at the card together.', 'On your worksheet, write the three you like best.'], 'three ways, in your own words.', None, card=['Name a person who earns your trust.', 'Name a backup.', 'Give only the powers you need.', 'Ask for a record of money in and out.', 'Have a second person check it.'], card_head='Ways to stay safe', write='Three ways I would stay safe:', notes='Ruth uses several of these. We will find each one on her form.'),
                 tell('You can take it back.', ['[Revoke] means cancel. Do it in writing while you can still decide.', 'Tell the agent and give the written notice to every bank or office that has the form.', 'A new form does not cancel an old one unless it says so.'],
                      'That last point is easy to miss. If learners have an older power of attorney, they should ask an attorney or legal aid how to cancel it.'),
                 check('A neighbor offers to be Ruth’s agent and wants her to sign today. What should she do?', ['Sign, so it is done', 'Wait, and talk with someone she trusts', 'Sign, but only the first page'], 1, 'A good agent does not mind waiting. Pressure and hurry are warning signs.'),
             ]),
        dict(app='form', jump='Practice: who and what', goals=[1], title='Fill in who, and what they can do',
             what='The practice form follows the form printed in West Virginia law. Everything on it is about Ruth.', make='Sections 1 to 4 of the practice form.',
             start='An empty practice form.', finish='David is named. The risky powers are blank.',
             slides=open_practice(5, 'financial') + [
                 step('Read the warning first', ['Read [In plain words] together.', 'Click [Next section].'], '[Section 2 of 9], Choose an agent.', form(1, 'Read this first', [('text', 'The agent can act right away, even while Ruth is well. It does not cover health care.', '')], ['1', 'button']), notes='The full warning is just below, in the words of the law. It tells the person to get legal advice if they have questions.'),
                 step('Name David as the agent', ['In the first box, type «' + R.NAME + '» and press {Tab}.', 'Fill in David’s name, address and phone from the green words.'], 'David named as agent.', form(2, 'Choose an agent', [('field', 'I (name of principal)', R.NAME), ('field', 'Agent: name', DAVID['name']), ('field', 'Agent: phone', DAVID['phone'])], ['1', '2']), notes='The principal is the person signing. Here that is Ruth. First name goes first on this form.'),
                 step('Name Karen as the backup', ['Scroll down. Fill in Karen’s name, address and phone. Leave the second backup blank.', 'Click [Next section].'], '[Section 3 of 9], General authority.', form(2, 'Choose an agent', [('field', 'Successor agent: name', KAREN['name']), ('field', 'Successor agent: phone', KAREN['phone']), ('field', 'Second successor', '')], ['1', 'button']), notes='Without a backup, the form ends if David cannot serve.'),
                 tell('General authority: the everyday jobs.', ['The form lists 13 subjects, such as banks, insurance and taxes.', 'Put your initials beside each one you want to give.', 'Or initial one line: [All Preceding Subjects].', 'No initials means no power for that line.'], 'Scroll through the list on the big screen. Ruth gives them all. A person can give only one or two. That is one way to stay safe.'),
                 step('Give Ruth’s general authority', ['Scroll to [All Preceding Subjects]. Type «RD» in its box.', 'Click [Next section].'], '[Section 4 of 9], Specific authority.', form(3, 'General authority', [('field', 'Retirement Plans', ''), ('field', 'Taxes', ''), ('field', 'All Preceding Subjects', 'RD')], ['3', 'button']), stuck=('Typed RD on the wrong line?', 'Click the box and press {Backspace} to clear it.'), notes='RD is for Ruth Dawson. On paper, a person writes their own initials in pen.'),
                 step('Stop and think. Leave these blank.', ['Read the warning and the nine lines together. Type nothing.', 'Click [Next section].'], '[Section 5 of 9]. Every line in Section 4 is still blank.', form(4, 'Specific authority', [('text', 'CAUTION: INITIAL ONLY the specific authority you WANT to give your agent.', ''), ('field', 'Make a gift', '')], ['1', 'button']), notes='These lines can give away property or change who gets it. Some people need one, but an attorney should explain it first. Blank means the agent may not do it.'),
                 check('Ruth leaves “Create or change a beneficiary designation” blank. What can David do?', ['Change it if he thinks it helps', 'Change it if Karen agrees', 'He cannot change it'], 2, 'The form says the agent may not do these acts unless the line is initialed. Blank protects the names Ruth chose in Week 3.'),
             ]),
        dict(app='form', still=True, jump='Practice: rules', goals=[1, 2], title='Add rules, and see when it starts and stops',
             what='Ruth can add her own rules. She adds two to protect herself.', make='Sections 5 to 8 of the practice form.',
             start='The powers are chosen.', finish='A finished practice form, not signed.',
             slides=[
                 step('Add two rules', ['Click the box. Type the first rule: «My agent will not be paid for time, but may be paid back for costs.»', 'Type the second rule from the green words.'], 'two rules in the box.', form(5, 'Limits and special instructions', [('field', 'Special instructions', 'My agent will not be paid for time…')], ['1']), notes='The second rule: every three months, David gives Karen a list of money in and money out. Now two people are watching. Type slowly. It is fine to shorten it.'),
                 step('Move to the next section', ['Check that both rules are there.', 'Click [Next section].'], '[Section 6 of 9], When it starts, and how long it lasts.', form(5, 'Limits and special instructions', [('field', 'Special instructions', '…Every three months, my agent will give my daughter, Karen, a list…')], ['1', 'button']), notes='If the form says nothing about pay, the agent can take reasonable pay. That is why Ruth wrote a rule.'),
                 read('When it starts', [O.EFFECTIVE], 'Immediately means the day it is signed and notarized. Not later, and not only if you get sick.', foot='In plain words: it starts the day you sign, unless you write something else.'),
                 tell('Durable. Then it ends.', ['[Durable] means it still works if you can no longer decide.', 'It ends when you die. Then your will and the executor take over.', 'It ends when you revoke it.', 'It ends if the agent cannot serve and there is no backup.'], 'The end at death matters. An agent cannot use the form to pay for a funeral or close an account after the person dies.'),
                 step('Leave the last two lines blank', ['Find the two [Nominee] boxes. Leave them blank.', 'Click [Next section].'], '[Section 7 of 9], Signature and notary.', form(6, 'When it starts, and how long it lasts', [('field', 'Nominee for my estate (optional)', ''), ('field', 'Nominee for my person (optional)', '')], ['1', 'button']), notes='These name someone for a court to consider if it ever needs to appoint a guardian or conservator. They are optional. Send questions to an attorney.'),
                 step('Read the signature page', ['Find the locked notary line.', 'Click [Next section].'], '[Section 8 of 9], What the agent promises.', form(7, 'Signature and notary', [('locked', 'Your signature, and date', 'Not signed'), ('locked', 'Notary public', 'Not notarized')], ['2', 'button']), notes='This form has a place for a notary and no lines for witnesses. The medical form needs both.'),
                 step('Read what David promises', ['Read [In plain words] together.', 'Click [Next section].'], '[Finished], and “Every practice box is filled in.”', form(8, 'What the agent promises', [('text', 'Do what Ruth would want. Keep her money apart. Write down every dollar. Stop when she dies or cancels the form.', '')], ['1', 'button']), stuck=('It says boxes are still empty?', 'That is fine for practice. Use [Go to] at the top to find an empty one.'), notes='A good way to test an agent: hand them these pages and ask, “Will you do this?”'),
                 check('Ruth signs the real form on Monday. She feels fine. When can David use it?', ['On Monday', 'Only when a doctor says she is ill', 'After she dies'], 0, 'It starts right away unless she writes something else. After she dies, it no longer works.'),
                 close_practice(),
             ]),
        dict(app='word', jump='The registry', goals=[3], title='Prepare the registry cover sheet',
             what='The [WV e-Directive Registry] keeps a copy of your medical form for the people treating you.', make='a cover sheet for faxing or mailing Ruth’s medical form.',
             start='A cover sheet with empty boxes.', finish='A saved cover sheet, ready to go with a signed form.',
             slides=[
                 tell('What the registry does.', ['It keeps a copy of your [medical] form.', 'Health care providers who treat you can see it in an emergency.', 'Joining is a choice. The form is valid either way.', 'Your financial form does [not] go there.'],
                      'Ruth marked “Yes, I opt in” last week. Tell the class to give copies to their doctor and representative too. The registry does not replace that.'),
             ] + open_starter(5, on_course_page=True) + [
                 step('Add the fax number', ['Click the box next to [Fax]. Type «844-616-1415»', 'Click the box next to [From]. Type «' + R.NAME + '»'], 'the fax number and Ruth’s name.', cover(('To', 'Phone', 'Fax', 'From'), ['2,2', '3,2']), stuck=('Clicked the wrong box?', 'Press {Ctrl} and {Z} together to undo, then click again.'), notes='One wrong digit sends private papers to a stranger. Read the number back in pairs.'),
                 step('Count the pages', ['Click the box next to [Pages, with this one]. Type «4»', 'Click the last box. Type «' + COVER[5][1] + '»'], 'every box filled in.', cover(tuple(k for k, _ in COVER), ['5,2', '6,2']), notes='The combined form is three pages. The cover sheet makes four.'),
                 step('Check before you send', ['Scroll down to [Before you send it]. Read the four lines together.', 'Say why each one matters.'], 'four boxes to check by hand on paper.', ('word_letter', dict(doc='Registry cover sheet', lines=[('Before you send it', 'h2'), ('The form is signed, witnessed and notarized.', 'check'), ('“Yes, I opt in” is marked on the form.', 'check'), ('Every page of the form is here, in order.', 'check'), ('I am sending a copy. The original stays with me.', 'check')], targets=[])), notes='Do not check them for Ruth. Her form is practice, so it is never sent.'),
                 tell('Fax it, or mail a copy.', ['[Fax]: 844-616-1415. Keep the page that says it went through.', '[Mail]: the address is on the cover sheet.', 'Call 304-293-0695 to ask if it arrived.', 'Older form with no opt-in box? Ask for the [registry sign-up form].'],
                      'Many libraries, clinics and shipping stores have a fax machine. Some charge. If plans change later, send the new form or the Center’s revocation form the same way.'),
                 check('Which papers should Ruth fax to the registry?', ['A copy of her signed medical form', 'Her financial power of attorney', 'Her original will'], 0, 'The registry is for medical forms. The financial form goes to the agent and the bank. The original will stays safe at home or with an attorney.'),
             ]),
    ],
    early=dict(app='paper', points=['Find the agent’s duties on the blank financial form. Take turns reading one aloud.', 'As a class, list who should get a copy of each form: medical, then financial.', 'Say the fax number together, then check it against the cover sheet.'],
               notes='Medical copies: representative, backup, doctor, hospital, registry. Financial copies: agent, backup and the bank, when the person is ready.'),
    wrap=dict(steps=[save_and_close('word', 'Registry cover sheet')], show=['Your cover sheet has every box filled in.', 'You can say when a financial power of attorney starts and ends.', 'You can say which form goes to the registry.'],
              show_notes='A quick look at each screen is enough. Ask the last two questions to the whole class.',
              home='Read the blank financial form. Talk with the person you might name. [Do not sign yet.]', home_notes='Hand out the blank financial form, blank cover sheet and home sheet. Remind the class: next week, bring unsigned forms and a government photo ID if you want to sign.'),
    words=[('Agent', 'The person you name to handle your money and property.'), ('Principal', 'The person who signs and gives the power.'), ('Successor agent', 'The backup.'), ('Durable', 'Still works if you can no longer decide.'), ('Revoke', 'Cancel in writing.'), ('Registry', 'The state’s secure list of medical forms, for people who join.')],
    ws_note='Everything on this page is about Ruth, who is not real. ' + PASS,
    answer_note='Ruth’s choices are examples, not advice. Never tell a learner who to name or which lines to initial.',
    plan_scope='Today explains the state’s form and practices on a made-up person. Do not give legal advice. Send questions about a learner’s own form, a house, a trust or an older power of attorney to an attorney or legal aid.',
    bring=['Printed worksheets and home sheets', 'Blank financial power of attorney, one for each learner and two spares', 'Blank registry cover sheets', 'Helpful contacts sheets', 'A flash drive with the Week 5 starter and finished files'],
    quick=[('“Can one person do both jobs?”', 'Yes, on two separate forms.'), ('“Will my bank take it?”', 'Suggest asking the bank now. Some want to see it first or have their own form.'), ('“Does it have to be recorded?”', 'If it will be used for a house or land, ask the county clerk or an attorney.'), ('“I already have one.”', 'A new form does not cancel an old one unless it says so. Suggest legal help.'), ('Someone describes money being taken', 'Talk privately. Share the contacts sheet. Follow VUB’s own rules for reporting.')],
    done='You know both powers of attorney, and where each one goes. Next week: the family binder, then signing for anyone who is ready.',
    home_sheet='''<p class="g-intro">This page is for you. It is optional, and nobody collects it. Choosing no form is fine.</p>
<h2>1. Read the financial form</h2><p>Read the first page twice. Circle anything you don’t understand.</p>
<h2>2. Talk with the person you might name</h2><ul class="g-tick"><li>“Would you handle my bills if I couldn’t?”</li><li>“Would you keep a list of every dollar?”</li><li>“Would you be fine with someone checking that list?”</li></ul>
<h2>3. Think about limits</h2><p>Which jobs would you give: all of them, or only a few, such as banks and taxes?</p>
<h2>4. Leave the specific powers blank</h2><p>Talk with an attorney or legal aid before you initial any of those lines.</p>
<h2>5. Ask your bank</h2><p>“Do you accept the West Virginia power of attorney form, or do you have your own?”</p>
<h2>6. Want to sign next week? Bring:</h2><ul class="g-tick"><li>Your forms, filled in but not signed or dated</li><li>A current government photo ID</li></ul>
<h2 class="stop">Do not sign or date anything yet</h2><p>You sign in front of the notary. The medical form also needs two witnesses.</p>''',
)

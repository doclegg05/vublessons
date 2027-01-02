"""Week 6: the first days, the family binder, course review, then optional signing at the end of class."""
from kit import APPS, PASS, check, open_starter, ready, save_and_close, step, tell
from office import BINDER, FIRST_DAYS

HEAD = ['What to do', 'Who, or where to look']
DAYS = [[f'{i}. {t}', v] for i, (t, v) in enumerate(FIRST_DAYS, 1)]


def days(rows, targets):
    """Some lines of The first days. rows: line numbers. Lines the class types later show empty."""
    return ('word_table', dict(heading='The first days', head=HEAD, rows=[DAYS[r - 1] for r in rows], doc='Family binder', targets=targets))


REVIEW = [
    check('Ruth’s log says $2,260 came in and $1,790 went out. What is left?', ['$470', '$4,050', '$1,790'], 0, 'Money in minus money out is what is left.', app='excel'),
    check('A $180 bill comes once a year. How much should Ruth set aside each month?', ['$180', '$15', '$12'], 1, '$180 divided by 12 months is $15.', app='excel'),
    check('Ruth’s will and her life insurance form name different people. Who gets the insurance?', ['The person in the will', 'They split it', 'Usually, the person on the insurance form'], 2, 'The beneficiary form usually decides. That is why Ruth asked for a change form.', app='word'),
    check('Ruth signed the combined form. She has the flu and is thinking clearly. Who decides her care?', ['Ruth', 'Karen', 'The registry'], 0, 'The medical form waits until she cannot decide.', app='paper'),
    check('David is Ruth’s money agent. Which act is safest?', ['Mixing her money with his', 'Keeping a record of every dollar', 'Skipping records to save time'], 1, 'An agent must keep records and keep her money apart from his own.', app='paper'),
    check('Ruth wants her medical form in the state registry. What must be marked?', ['Yes, I opt in', 'All Preceding Subjects', 'Power of Attorney'], 0, 'The registry is a choice. The opt-in box on the medical form says yes.', app='paper'),
]

WEEK = dict(
    title='Ready for family, ready to sign', apps=APPS, example_app='word', open_minutes=10, ready_minutes=5, wrap_minutes=10, minutes=[26, 18],
    hero='Plan the first days, and sign your forms if you are ready.',
    scene=dict(head='Karen’s hardest week', lines=['When Ruth’s husband died, nobody knew where things were.', 'Karen spent days looking for papers.', '“I want one binder.”']),
    hero_notes='This can bring up a recent loss. ' + PASS + ' Say that signing comes at the end of class and is always optional.',
    warm='What is one thing a family member once did that made a hard time easier?',
    warm_notes='Keep it gentle and short. Food, a phone call and a ride all count. Passing is fine.',
    goals=[
        dict(app='word', short='List what family does first', text='Put the first steps after a death in order and say who does each one.', items='19'),
        dict(app='word', short='Handle bills and calls after a death', text='Say who pays a person’s bills after death, and what to do when a collector calls.', items='20'),
        dict(app='word', short='Put a family binder together', text='List what goes in a family binder and tell one trusted person where it is.', items='7, 19'),
    ],
    goals_foot='Then we review, and anyone who is ready can sign.',
    goals_notes='Read each goal aloud. Ask privately, not in front of the class, who plans to sign today.',
    outcomes=[
        'Each learner saves the Family binder and completes lines 2, 5 and 6 of The first days. The class can say who pays the bills after a death.',
        'Each learner fills in who knows where the binder is, and can name what goes in it.',
    ],
    ready=ready(6), before=[],
    parts=[
        dict(app='word', jump='The first days', goals=[0, 1], title='Plan the first days',
             what='A short list helps when it is hard to think. We finish Ruth’s list for her family.', make='a list of who does what.',
             start='A starter file with three empty boxes.', finish='A saved list with six steps and a name beside each one.',
             slides=open_starter(6) + [
                 tell('First, people. Then paperwork.', ['If someone dies at home, call [hospice] if they had it. If not, call [911].', 'Call close family and a [funeral home].', 'Most paperwork can wait a few days.', 'If they served in the military, tell the funeral home.'],
                      'Go slowly here. The funeral home can help arrange burial in a VA national cemetery. That office is 800-535-1117. VA benefits questions go to 800-827-1000.'),
                 step('Add the funeral home', ['In line 2, click the empty box. Type «' + DAYS[1][1] + '»', 'Read lines 1 to 3 together.'], 'the funeral home’s name and number in line 2.', days([1, 2, 3], ['2,2']), stuck=('Clicked the wrong box?', 'Press {Ctrl} and {Z} together to undo, then click again.'), notes='You can compare prices by phone before you need one. Funeral homes must give prices over the phone when asked.'),
                 tell('Order certified death certificates.', ['Banks, insurance and pensions each may want one.', 'The funeral home can usually order them.', 'Or ask the state [Vital Registration Office] in Charleston. Copies cost $12 each.', 'Ask each office if it needs a certified copy or a plain one.'], 'The price was checked December 29, 2026. Certified means it has the official seal. The office takes orders in person, by mail and online.'),
                 step('Add who makes the calls', ['In line 5, click the empty box. Type «Karen»', 'In line 6, click the empty box. Type «David»'], 'a name beside all six lines.', days([4, 5, 6], ['2,2', '3,2']), notes='The funeral home usually reports the death to Social Security. The family should still check. The number is 800-772-1213, by phone or in person only. Social Security does not pay for the month a person dies. The payment that comes the next month must go back, so do not spend it. Tell the bank too.'),
                 tell('Who pays the bills after a death?', ['The person’s [estate] pays: the money and property they left.', 'Family usually does [not] pay from their own money.', 'You may owe if you co-signed, held a joint account, or your state’s rules for spouses say so.', 'Do not promise to pay by phone. Ask for it in writing.'],
                      'This comes from the Federal Trade Commission. People who settle the estate should pay bills in the right order, so tell them to get legal help before they pay or hand out money.'),
                 check('A collector calls Karen about her mother’s old credit card. Karen never signed for it. What should she do?', ['Pay it today from her own savings', 'Ask for the bill in writing, and do not promise to pay', 'Give the caller her bank number'], 1, 'The estate usually pays, not the family. Asking for it in writing also helps stop scams.'),
                 check('Ruth has died. Can David still use the financial power of attorney?', ['Yes, for a year', 'Yes, to pay for the funeral', 'No, it ended when she died'], 2, 'The form ends at death. The executor named in the will takes over, after the county approves it.'),
             ]),
        dict(app='word', still=True, jump='The binder', goals=[2], title='Put the binder together',
             what='The [family binder] holds everything from this course in one place.', make='a checklist of what goes in Ruth’s binder.',
             start='The first page is done.', finish='A binder page that names who knows where it is.',
             slides=[
                 step('Find what we already made', ['Scroll down to [What goes in the binder]. Read the list together.', 'Say which week we made each of the first four.'], 'nine lines, each with a small box.', ('word_letter', dict(doc='Family binder', lines=[('What goes in the binder', 'h2')] + [(b, 'check') for b in BINDER[:4]], targets=[])), notes='The line itself says the week. You already did most of the work.'),
                 step('Find what is left', ['Read the last five lines together.', 'On your worksheet, write one paper you want to find at home.'], 'one paper on your worksheet.', None, write='One paper I want to find:', notes='Will, insurance, birth or military papers, funeral wishes, people to call. No need to share.'),
                 step('Say who knows where it is', ['Scroll down. Click the empty line under [Who knows where this binder is].', 'Type «Karen Mills»'], 'Karen’s name on the last line.', ('word_letter', dict(doc='Family binder', lines=[('Who knows where this binder is', 'h2'), ('Karen Mills', 'body')], targets=['2'])), notes='A binder nobody can find does not help. One or two trusted people is enough.'),
                 tell('Where should the binder live?', ['Somewhere safe at home that your person can reach.', 'Medical form: near the front, easy to grab.', 'Bank box: family may not be able to open it right away.', 'Look at it once a year.'], 'Some people keep a copy of the medical form by the front door or on the refrigerator for emergency crews. Never put passwords or full account numbers in the binder.'),
                 check('Which paper would the hospital need first?', ['The budget', 'The medical form', 'The car title'], 1, 'The medical form names who speaks for you. Keep it near the front.'),
             ]),
    ],
    early=dict(app='word', points=['Read the blank binder page together. Say what you would write on line 1.', 'As a class, list five people or places to call that are not on Ruth’s list.', 'Plan one yearly day to update your binder.'],
               notes='Others to call: work, church, landlord, car insurance, phone company, a friend to watch the pet or the house.'),
    wrap=dict(steps=[save_and_close('word', 'Family binder')], show=['All six lines of The first days have a name or a place.', 'You can say who usually pays the bills after a death.', 'You can name one person who will know where your binder is.'],
              show_notes='A quick look at each screen is enough.',
              home='Start your binder with one page. Next week is [test day]: no lesson, just the test and the last class papers.', home_notes='Hand out the blank binder page and the Where to get this signed sheet. Next week also has time to sign for anyone who is not ready today.'),
    after=[
        dict(jump='Course review', name='Review', app='paper', minutes=15, label='Course review: answer together', before_wrap=True, slides=REVIEW,
             ws='We answer review questions together from the big screen. Nothing to write.', ws_write=False, answer='These are group questions, not test questions. Re-teach anything the class misses.'),
        dict(jump='Signing (optional)', name='Signing', app='paper', minutes=36, label='Private form check and optional signing',
             ws='Signing is a choice. You can sign today, next week, somewhere else, or not at all.',
             answer='Staff may point out a blank line. Staff never suggest an answer. VUB keeps no copy of any form.',
             slides=[
                 tell('Signing is your choice.', ['Sign today, next week, somewhere else, or not at all.', 'Your form is private. You don’t have to show the class.', 'We can point to a blank line. We can’t tell you what to write.', 'Not signing? Work on your binder page.'],
                      'With no notary present, skip to the slide called No notary today. Everyone leaves with a finished form that is not signed.', label='Before we sign'),
                 step('Check your own form', ['Read your form from the first page to the last.', 'Use the card. Raise your hand for a private question.'], 'a complete form with no signature and no date yet.', None, card=['My name and address are right.', 'Phone numbers are right.', 'I read every printed part, and I agree with it.', 'I marked yes or no for the registry.', 'Blank lines are blank on purpose.'], card_head='Private form check', notes='The registry line is on the medical form only. If someone is unsure about any part, suggest waiting. Next week is fine.'),
                 step('Come to the signing table', ['Bring your form and your photo ID.', 'Wait for the notary to be ready before you sign.'], 'you, the notary, and two witnesses for a medical form.', None, card=['Medical form: two witnesses and a notary', 'Financial form: a notary', 'One person at a time'], card_head='Who needs to be there', notes='Set the table apart from the class. Witnesses must meet every rule on the Who can witness? sheet and be willing. Plan on people other than the notary. ID must be current or expired no more than three years.'),
                 step('Sign in front of everyone', ['You sign and date the form.', 'Each witness reads the witness statement, then signs and dates.'], 'your signature and, on a medical form, two witness signatures.', None, card=['Everyone watches everyone sign.', 'Nobody signs ahead of time.', 'A witness who does not fit the rules says so.'], card_head='At the table', notes='The financial form has no witness lines. Follow the notary’s directions on the order.'),
                 step('Let the notary finish', ['The notary fills in the last part, then signs and stamps it.', 'Look over every page before you leave the table.'], 'a stamp, a date and no empty signature lines.', None, card=['Is the date filled in?', 'Can you read the stamp?', 'Are all the pages together?'], card_head='Before you leave the table', notes='The notary cannot give legal advice or fill in choices.'),
                 step('Make copies and send them', ['Keep the original where it is easy to find.', 'Give copies to the people on the card.'], 'a short list of who gets a copy.', None, card=['Medical: representative, backup, doctor', 'Registry, if you opted in: fax or mail', 'Financial: agent, backup, and your bank'], card_head='Who gets a copy', notes='Learners send their own registry copy with the cover sheet from Week 5. VUB keeps no copies. Clear the copier glass and any saved scans.'),
                 tell('No notary today? You still have a plan.', ['Take your form home. [Leave it unsigned and undated.]', 'Call a bank, library, shipping store or county office. Ask if they have a notary.', 'Ask: “May I bring my own two witnesses?”', 'The sheet [Where to get this signed] has the steps.'], 'Some banks will not notarize these forms. That is why calling first matters. Anyone can also sign in class next week if a notary is coming.', label='Another way to sign'),
                 tell('Class complete. Next week is test day.', ['The test has 20 questions. It covers what we did together.', 'Then we finish class papers.', 'Missed signing today? Bring your form and photo ID.', 'Thank you for doing this for your family.'], 'Thank everyone. Collect nothing. Check tables and the copier for forms left behind. Close Ruth’s files on every computer.', label='See you next week'),
             ]),
    ],
    words=[('Estate', 'The money and property a person leaves.'), ('Executor', 'The person named in a will to settle the estate.'), ('Certified copy', 'An official copy with a seal.'), ('Family binder', 'One place for your papers, lists and forms.'), ('Notarize', 'A notary checks your ID, watches you sign, and stamps the form.')],
    ws_note='Everything in the lesson is about Ruth, who is not real. ' + PASS,
    answer_note='Wording can differ. Check that each line has a person or a place.',
    plan_scope='Today covers the first days and the paperwork, then optional signing. Do not give legal advice or fill in anyone’s form. Send questions about settling an estate to an attorney or legal aid.',
    bring=['Printed worksheets, blank binder pages and “Where to get this signed” sheets', 'Two eligible witnesses who are not the notary, and a notary if one is coming', 'A quiet table for signing, black pens, and the “Who can witness?” sheet', 'Spare blank forms, blank cover sheets, a copier or scanner', 'A flash drive with the Week 6 starter and finished files', 'Tissues and water'],
    quick=[('Someone is not ready', 'Fine. Next week, somewhere else, or never.'), ('“What should I write here?”', '“I can’t tell you that. You can leave it for now and ask your doctor or legal aid.”'), ('A witness is related', 'They cannot witness a medical form. Find another person.'), ('ID is expired', 'It may be used if it expired no more than three years ago. The notary decides.'), ('“Do I have to pay Mom’s bills?”', 'Usually the estate pays. Share the helpful contacts sheet.')],
    done='', home_sheet='',
)

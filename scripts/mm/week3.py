"""Week 3: one Word page that tells the family where everything is."""
import ruth as R
from kit import APPS, check, open_starter, read, ready, save_and_close, screen, step, tell

LEAVE_OUT = 'Leave out full account numbers and passwords.'
SHEETS = {h: (head, [r for r, _ in rows]) for h, head, rows in R.WHERE}


def pic(heading, done, targets=(), active=None, extra=None):
    """One table from the page. done: how many rows are filled in; later rows show only their first box."""
    head, rows = SHEETS[heading]
    shown = [r if i < done else [r[0]] + [''] * (len(r) - 1) for i, r in enumerate(rows)] + (extra or [])
    return ('word_table', dict(heading=heading, head=head, rows=shown, targets=targets, active=active))


WEEK = dict(
    title='Where everything is', apps=APPS, example_app='word', open_minutes=10, ready_minutes=5, wrap_minutes=13, minutes=[26, 22, 22, 22],
    hero='Make one page your family can find and use.',
    scene=dict(head='Karen’s phone call', lines=['“Mom, if you were in the hospital, which bills would I pay?”', 'Ruth knew the answer.', 'Karen did not.']),
    hero_notes='Ruth keeps all of this in her head. Today it goes on one page.',
    warm='If someone had to help you for a week, what would they need to find?',
    warm_notes='Take two or three answers. Expect bills, medicine, pet food, keys, passwords. Nobody needs to say where theirs are kept.',
    goals=[
        dict(app='word', short='List accounts and bills safely', text='List accounts and bills in a Word table without full account numbers or passwords.', items='7'),
        dict(app='word', short='Check who gets what', text='Explain that a beneficiary form usually decides who gets an account, even if a will says something else.', items='8'),
        dict(app='word', short='Say what a will does', text='Tell what a will does, where it should be kept, and who can help write one.', items='9'),
        dict(app='word', short='Share the page with one person', text='Add people to call, print the page, and choose who should know where it is.', items='7'),
    ],
    goals_foot='We fill in Ruth’s page. You take a blank one home.',
    goals_notes='Read each goal aloud. Remind the class not to type their own accounts on these computers.',
    outcomes=[
        'Each learner saves the file as Where everything is and fills in the credit card, electric and Medicare supplement rows.',
        'Each learner fills in the life insurance rows and marks the old beneficiary for a change.',
        'Each learner fills in the will row and adds a new row with Tab.',
        'Each learner completes People to call, checks Print preview, and names a safe place to keep the page.',
    ],
    ready=ready(3), before=[], after=[],
    parts=[
        dict(app='word', jump='Accounts and bills', goals=[0], title='List accounts and bills',
             what='Word can hold a [table]: boxes in rows, like a paper form.', make='a list of Ruth’s accounts and bills.',
             start='A starter file on the course page.', finish='A saved file with six tables. The first two are complete.',
             slides=open_starter(3) + [
                 screen('Find your way around the page', ['The big heading says whose page it is.', 'The warning says what to leave out.', 'Each table has a heading, like [Accounts].', 'Press {Tab} to move to the next box.'],
                        ('word_letter', dict(doc='Where everything is', lines=[('Where everything is: Ruth Dawson', 'h1'), ('Last updated:', 'body'), ('Leave out full account numbers.', 'body'), ('Accounts', 'h2')], targets=['1', '3', '4'])), 'Scroll down together to see all six tables: Accounts, Bills, Insurance, Beneficiaries, Papers and People to call.'),
                 tell('Say where it is. Leave out the numbers.', ['[Write]: the bank’s name, the kind of account, where statements are kept.', '[Leave out]: full account numbers, passwords, PINs, Social Security numbers.', 'A lost page should help your family, not a thief.'],
                      'Ask: how would the family find the account number? It is on the statement in the blue folder. The page only needs to point there.'),
                 step('Add today’s date', ['Click at the end of the [Last updated] line.', 'Type today’s date.'], 'the date at the end of that line.', ('word_letter', dict(doc='Where everything is', lines=[('Where everything is: Ruth Dawson', 'h1'), ('Last updated: today’s date', 'body'), (LEAVE_OUT, 'body')], targets=['2'])),
                      notes='A date tells the family whether the page is current. Learners type the real date.'),
                 step('Fill in the credit card', ['Under [Accounts], click the empty box next to Credit card. Type «Example Card Company» and press {Tab}.', 'Type «Paid in full each month»'], 'both boxes in the last row filled in.', pic('Accounts', 3, targets=['3,2', '3,3']),
                      stuck=('A new row appeared?', 'You pressed Tab one time too many. Press {Ctrl} and {Z} together to undo it.'), notes='Tab moves to the next box. Do not press Tab after the last box in a table, because Word adds a new row.'),
                 step('Fill in the electric bill', ['Under [Bills], click the empty box next to Electric. Type «3rd» and press {Tab}.', 'Type «Automatic, from checking»'], 'the Electric row filled in.', pic('Bills', 3, targets=['3,2', '3,3']), notes='Automatic payments keep going even when someone is sick. The family needs to know which ones they are.'),
                 step('Fill in the Medicare supplement', ['Click the empty box next to Medicare supplement. Type «28th» and press {Tab}.', 'Type «Automatic, from checking»'], 'all four bills filled in.', pic('Bills', 4, targets=['4,2', '4,3']), notes='Rent is the only bill Karen would have to pay by hand. Ask the class to find it.'),
                 check('Ruth is in the hospital for a week. Which bill needs Karen’s help?', ['Electric', 'Rent', 'Phone and internet'], 1, 'Rent is paid by check. The other two come out of checking by themselves. The page answered the question.'),
             ]),
        dict(app='word', still=True, jump='Beneficiaries', goals=[1], title='Check insurance and beneficiaries',
             what='A [beneficiary] is the person named to receive an account or policy when you die.', make='a list that shows one name that needs to change.',
             start='The life insurance rows are empty.', finish='An old name is marked “Ask for a change form.”',
             slides=[
                 step('Find the life insurance', ['Under [Insurance], click the empty box next to Life insurance. Type «Old Sample Life» and press {Tab}.', 'Type «Metal box, hall closet»'], 'the Life insurance row filled in.', pic('Insurance', 3, targets=['3,2', '3,3']), notes='Old policies are easy to forget. Families miss them when nobody knows they exist.'),
                 tell('The beneficiary form usually wins.', ['Life insurance, retirement accounts and some bank accounts each have their own form.', 'The money goes to the name on that form, [even if a will says something else].', 'Marriage, divorce, a birth or a death: check the form.'],
                      'Say “usually.” Some plans have special rules for husbands and wives. The company that holds the account can tell you who is named. Pay on death is another name for this on bank accounts.'),
                 step('Write down who is named', ['Under [Beneficiaries], click the empty box next to Life insurance. Type «Helen, my sister» and press {Tab}.', 'Type «No. Ask for a change form.»'], 'the row shows Helen, and a note to change it.', pic('Beneficiaries', 2, targets=['2,2', '2,3']), notes='Ruth named her sister long ago. She now wants Karen and David. Writing it here does not change it. Only the company’s form does.'),
                 check('Ruth’s will leaves everything to Karen and David. Her old life insurance names Helen. Who gets the insurance money?', ['Karen and David', 'Helen', 'The bank'], 1, 'The insurance company pays the person on its own form. To change it, Ruth asks the company for a beneficiary change form.'),
                 step('Write your own reminder', ['Think of the accounts or policies you have. Do not write any numbers.', 'On your worksheet, write one you want to check at home.'], 'one item on your worksheet, or a blank line. Passing is fine.', None, write='One beneficiary form I want to check:', notes='Do not ask anyone to share. The home sheet has the question to ask when they call.'),
             ]),
        dict(app='word', still=True, jump='Papers and wills', goals=[2], title='List the important papers',
             what='A [will] says who gets your property and who is in charge of settling it.', make='a list of papers and where each one is kept.',
             start='The Papers table is missing the will.', finish='The will is listed, plus one new row.',
             slides=[
                 step('Say where the will is', ['Under [Papers], click the empty box next to Will.', 'Type «Metal box, hall closet»'], 'the Will row filled in.', pic('Papers', 3, targets=['3,2']), notes='A will nobody can find does not help. The page says where the original is.'),
                 tell('What a will does, and does not do.', ['It names who gets your property and who settles your affairs. That person is the [executor].', 'It works [only after death]. It does not help while you are sick.', 'It usually does not change a beneficiary form.'],
                      'The forms in Weeks 4 and 5 are for while you are alive. The will is for after. They do different jobs, and one does not replace the other.'),
                 read('We do not write wills in this class.', ['In West Virginia, a will must be in writing and signed. Two witnesses sign too, together with you, unless the whole will is in your own handwriting.', 'A small mistake can undo it. [Ask an attorney or a legal aid office] about a will.'],
                      'This is general information from West Virginia Code 41-1-3, not advice. The helpful contacts sheet lists West Virginia Senior Legal Aid and Legal Aid of West Virginia. Call first: neither has confirmed to us that it writes wills.', foot='This class is education, not legal advice.'),
                 step('Add a new row', ['Click at the end of the last box in the [Papers] table, after “closet”.', 'Press {Tab}.'], 'a new empty row at the bottom of the table.', pic('Papers', 3, active=(4, 1), extra=[['', '']]),
                      stuck=('The cursor only moved over?', 'You were not in the last box. Press {Tab} again until a new row appears.'), notes='This is how a page grows with the family. No menus needed.'),
                 step('Fill in the new row', ['Type «Marriage certificate» and press {Tab}.', 'Type «Metal box, hall closet»'], 'four papers listed, and where each one is.', pic('Papers', 3, targets=['4,1', '4,2'], extra=[['Marriage certificate', 'Metal box, hall closet']]), notes='Other papers people list: military papers, deed or lease, divorce papers, burial plot papers, Social Security card.'),
                 check('When does a will start to work?', ['As soon as it is signed', 'When you go into the hospital', 'After you die'], 2, 'A will has no power while you are alive. That is why we need the medical and financial forms too.'),
             ]),
        dict(app='word', still=True, jump='People to call', goals=[3, 0], title='Finish, print and share',
             what='The page only works if one person you trust knows where it is.', make='a finished page, ready to print.',
             start='One phone number is missing.', finish='A complete page, checked in Print preview.',
             slides=[
                 step('Add David', ['Under [People to call], click the empty box next to David Dawson. Type «Son, in Ohio» and press {Tab}.', 'Type «614-555-0163»'], 'David’s row filled in.', pic('People to call', 2, targets=['2,2', '2,3']), notes='Made-up numbers use 555. Read the number in three parts.'),
                 step('Add the doctor', ['Click at the end of David’s number and press {Tab} for a new row.', 'Type «Dr. Sample», press {Tab}, type «Doctor», press {Tab}, type «304-555-0170»'], 'three people in the table.', pic('People to call', 2, targets=['2,3', '3,1'], extra=[['Dr. Sample', 'Doctor', '304-555-0170']]),
                      notes='Others to list: a neighbor with a key, clergy, an attorney, an insurance agent, the person who cares for a pet.'),
                 step('Look for anything unsafe', ['Read the page from top to bottom.', 'Look for full account numbers, passwords or Social Security numbers.'], 'none of those. Ruth’s page only says where things are.', None, card=['Safe: “Savings, Sample Community Bank”', 'Not safe: the full account number', 'Safe: “Statements: blue folder”', 'Not safe: “My password is…”'], card_head='Safe or not?', notes='Read each line on the card and have the class answer together.'),
                 step('See the printed page', ['Press {Ctrl} and {P} together.', 'Look at the preview. Click the back arrow at the top left to return.'], 'a small picture of the page before it prints.', None, card=['The heading is at the top.', 'No table runs off the side.', 'The page count is at the bottom.'], card_head='Check in the preview',
                      notes='Print one copy only if the lab allows it. The preview is enough for today.'),
                 tell('Pick a safe place, and tell one person.', ['[Good]: a folder or lockbox at home that one trusted person can open.', '[Careful]: a bank safe-deposit box can be hard for family to open right away.', 'Update the page once a year, or when something changes.'],
                      'Ruth keeps hers in the blue folder and told Karen. Birthdays and tax time are easy yearly reminders.'),
                 check('Where should Ruth keep the finished page?', ['In an email to the whole family', 'In the blue folder, and Karen knows', 'Taped to the refrigerator'], 1, 'It is private, it is findable, and one trusted person knows. That is all it needs.'),
             ]),
    ],
    early=dict(app='word', points=['Add a row under [Bills] for one more bill, such as water. Say how it is paid.', 'Add a row under [Insurance] for renters insurance: Sample Mutual, blue folder.', 'As a class, list five papers people forget. Write them on the board.'],
               notes='Do these together if there is time. Papers people forget: storage unit, burial plot, military discharge, old savings bonds, pet records.'),
    wrap=dict(steps=[save_and_close('word', 'Where everything is')], show=['The life insurance row says to ask for a change form.', 'The Papers table has a new row.', 'There are no full account numbers anywhere.'],
              show_notes='A quick look at each screen is enough.',
              home='Take a blank page. Fill in one table this week. It is yours, and we never collect it.', home_notes='Hand out the Do yours at home sheet, a printed blank page and the helpful contacts sheet. Tell the class that next week is about medical wishes, and that nobody has to choose anything.'),
    words=[('Beneficiary', 'The person named on a form to receive an account or policy.'), ('Will', 'Says who gets your property after you die.'), ('Executor', 'The person who settles your affairs after you die.'), ('Automatic payment', 'A bill that comes out of your account by itself.')],
    ws_note='We use Ruth’s made-up information. Do not type your own accounts, numbers or passwords on a class computer.',
    answer_note='Everyone types the same made-up information. Small wording differences are fine.',
    plan_scope='Today covers what a will does, not how to write one. Send questions about a person’s own will to an attorney or legal aid.',
    bring=['Printed worksheets, home sheets and blank pages', 'Printed helpful contacts sheets', 'A flash drive with the Week 3 starter and finished files', 'Paper in the printer, if learners will print'],
    quick=[('Beneficiary or will?', 'The form at the bank or insurance company usually decides. The will covers property with no form of its own.'), ('“Can you help with my will?”', 'No. Offer the helpful contacts sheet.'), ('A row was added by mistake', 'Press {Ctrl} and {Z}.'), ('“Where do I put passwords?”', 'Not on this page. A sealed note in a locked place, or a password manager, is a separate choice to make at home.')],
    done='Ruth’s family can now find everything. Next week, we look at the medical forms, step by step and together.',
    home_sheet='''<p class="g-intro">This page is for you. It is optional, and nobody collects it.</p>
<h2>1. Fill in one table</h2><p>Start with bills. For each one, write when it is due and how it is paid.</p>
<h2>2. Make one phone call</h2><p>Call your life insurance or retirement plan and ask: “Who is named as my beneficiary, and how do I change it?”</p>
<h2>3. Find your papers</h2><ul class="g-tick"><li>Birth certificate</li><li>Marriage, divorce or military papers</li><li>Car title, deed or lease</li><li>Insurance policies</li><li>A will, if you have one</li></ul>
<h2>4. Tell one person</h2><p>Choose someone you trust. Tell them where the page is. You don’t have to show it to them.</p>
<h2>5. Think about next week</h2><p>Who would you want to speak for you if you were too sick to talk? You don’t have to decide, and you don’t have to share.</p>
<h2>Keep it safe</h2><p>Leave out full account numbers, passwords, PINs and Social Security numbers.</p>''',
)

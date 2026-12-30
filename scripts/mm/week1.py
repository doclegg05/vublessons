"""Week 1: pre-test, then log Ruth's month in Excel and see where the money goes."""
import ruth as R
from kit import APPS, check, log, open_starter, ready, save_and_close, screen, step, tell

typed = R.LOG[R.TYPED_FROM:]


def entry(i, title, notes='', stuck=None):
    day, what, cat, _, out = R.LOG[i]
    r = i + 2
    return step(title, [f'Click cell [A{r}]. Type «Mar {day}» and press {{Tab}}. Type «{what}» and press {{Tab}}.', f'Type «{cat}» and press {{Tab}} two times. Type «{out}» and press {{Enter}}.'],
                f'row {r} filled in, with «{out}» under [Money out].', log((r - 2, r + 1), active=f'E{r}', targets=[f'A{r}', f'E{r}'], upto=i + 1), stuck=stuck, notes=notes)


CATS = {'G1': 'Category', 'H1': 'Total out'}
CATS.update({f'G{i + 2}': c for i, c in enumerate(R.CATEGORIES)})
CATS.update({f'H{i + 2}': str(R.BY_CATEGORY[c]) for i, c in enumerate(R.CATEGORIES)})
CATS.update({'G9': 'All categories', 'H9': '1,790'})


def cats(**kw):
    kw.setdefault('active', 'H9')
    # Drawn with its real column letters: the picture shows columns F to H of the Money log.
    return ('sheet', dict(cells={**CATS, 'F1': ''}, rows=[1, 2, 3, 4, 5, 6, 7, 8, 9], widths=(0.5, 2, 1.4), first='F', book='Money log', tab='Money log', **kw))


WEEK = dict(
    title='Where the money goes', apps=APPS, example_app='excel', open_minutes=8, ready_minutes=5, wrap_minutes=12, minutes=[16, 22, 16, 16],
    hero='Follow one month of money, from payday to what is left.',
    scene=dict(head='Meet Ruth Dawson', lines=['71, retired, lives in Beckley', 'Daughter Karen, son David', 'Income: pension and Social Security', 'Her question: “Where does it all go?”']),
    hero_notes='Ruth is made up. We follow her for all seven weeks: her budget, her papers and her forms.',
    warm='What is one bill or cost that surprised you this year?',
    warm_notes='Take two or three answers. Listen for once-a-year bills and small monthly charges; both come back next week. Nobody needs to name an amount.',
    goals=[
        dict(app='excel', short='Record money in and money out in a log', text='Enter income and spending in a log, one line for each, with a date and a category.', items='1'),
        dict(app='excel', short='Total a month and find what is left', text='Use SUM to total money in and money out, then subtract to find what is left.', items='2'),
        dict(app='excel', short='See where the money goes by category', text='Read category totals and name the biggest one and the easiest one to change.', items='3'),
    ],
    goals_foot='We use Ruth’s numbers all day. Your own numbers stay private.',
    goals_notes='Read each goal aloud. Tell the class that a blank log goes home with them for their own numbers.',
    outcomes=[
        'Each learner opens the starter, allows editing, and saves it as Money log in the Money class folder.',
        'Each learner types the last six lines of Ruth’s month in rows 15 to 20, with a date, a category and an amount in Money out.',
        'Each learner enters SUM in D21 (2,260) and E21 (1,790), and =D21-E21 in E22 (470).',
        'Each learner finds the biggest category (Housing, 650), filters to Fun (91), and clears the filter.',
    ],
    ready=ready(1),
    before=[dict(jump='Pre-test', name='Pre-test', app='edge', minutes=25, label='Pre-test: 20 questions on your own',
                 ws='The pre-test shows where we are starting. It is not a grade. You answer by yourself. Everything after it, we do together.',
                 answer='The pre-test gives a starting point. Do not teach the answers today. Each question is covered in a later lesson.',
                 slides=[
                     step('Open the pre-test', ['Click the back arrow to return to the course page.', 'At the top, click [Take the pre-test].'], 'a page titled [Pre-Test].',
                          ('course_page', dict(target='test')), stuck=('Someone else’s name is showing?', 'Click [Start over] and begin a new test.'),
                          notes='If the site is down, hand out the paper copy.'),
                     step('Type your name and start', ['Click in the box and type your first and last name.', 'Click [Start the pre-test].'], '[Question 1 of 20].',
                          ('test_start', dict(form='Pre-Test')), notes='Read this out loud: when you submit, your name, your answers and your score go to Britt.'),
                     tell('Answer on your own.', ['Pick the best answer. A guess is fine.', 'Click [Next] to go on. Click [Back] to change an answer.', 'At the end, click [Submit my test], then [Yes, submit].', 'Finished? Read Ruth’s story on your worksheet.'],
                          'This is the one time today people work alone. Walk the room and help with the computer, not the answers. Help each person save or print their results page, then close it.', label='On your own'),
                 ],
                 ws_html='<div class="g-screen"><b>Ruth’s story:</b> Ruth Dawson is 71 and retired. Her husband, Tom, died three years ago. She rents a small house in Beckley and drives a paid-off car. She gets a pension and Social Security. Her daughter, Karen, lives nearby. Her son, David, lives in Ohio. Ruth pays her bills on time, but she is never sure what is left at the end of the month.</div>')],
    parts=[
        dict(app='excel', jump='Open the log', goals=[0], title='Open and save Ruth’s money log',
             what='Excel is a grid of boxes that can add for you. Each box is called a [cell].', make='your own copy of Ruth’s money log.',
             start='A starter file on the course page.', finish='A file named Money log, saved in Money class.',
             slides=open_starter(1) + [
                 screen('Find your way around the log', ['[Columns] have letters. [Rows] have numbers.', '[A15] means column A, row 15.', '[Category]: what kind of cost it is.', '[Money in] and [Money out] never share a column.'],
                        log((1, 7), active='A2', targets=['col:A', 'name_box', 'C1', 'D1', ('E1', None, 0)]), 'Ask everyone to point to column E, then row 4. Row 4 is Social Security, 1,640, in Money in.'),
                 check('Ruth’s Social Security payment is 1,640. Which column does it go in?', ['Money in', 'Money out', 'Category'], 0, 'It is money coming to her, so it goes under Money in. Keeping the two apart lets Excel total each one.'),
             ]),
        dict(app='excel', still=True, jump='Finish the month', goals=[0], title='Add the last six lines',
             what='One line for each time money moves: the date, what it was, the category and the amount.', make='a complete month: March, all 19 lines.',
             start='A log that stops on March 18.', finish='Rows 15 to 20 filled in, through March 28.',
             slides=[
                 tell('Write it down the day it happens.', ['Use the date, a few plain words, and the amount.', 'Give every line one [category], like Food or Car.', 'Use the same category name every time. Excel only adds names that match.'],
                      'Ask: where would you put a birthday card? Gifts and cards go in Giving here. There is no perfect answer. The point is to use the same name every time.'),
                 entry(13, 'Add the March 19 groceries', 'Press Tab to move right. Press Enter when the line is finished. The amount goes in column E because this is money out, so Tab is pressed twice after the category.',
                       ('The number landed under Money in?', 'Click it, press {Delete}, click the cell to its right and type it again.')),
                 entry(14, 'Add the gift', 'Say each cell name aloud as you go: A16, B16, C16, then skip D16, then E16.'),
                 entry(15, 'Add the gas', 'Excel may finish a word for you, in light shading. That is fine. Press Tab to accept it.', ('Excel finished the word wrong?', 'Keep typing the word you want. Your typing wins.')),
                 step('Add the last three lines', ['Start in cell [A18]. Fill in the three lines on the card, the same way.', 'Skip [Money in] each time: press {Tab} two times after the category.'], 'rows 18, 19 and 20 filled in. The last one is Medicare supplement.', None,
                      card=[f'Mar {d}  ·  {what}  ·  {c}  ·  {o}' for d, what, c, _, o in typed[3:]], card_head='Date · What it was · Category · Money out',
                      stuck=('Made a mistake?', 'Click the cell and type it again. The new words replace the old ones.'), notes='Read one line at a time and wait. Do all three together.'),
                 step('Check your lines', ['Compare your rows 15 to 20 with the big screen.', 'Fix any category that is spelled differently.'], 'six new lines that match.', log((15, 20), active='A15', targets=[]),
                      notes='Spelling matters in the Category column only, because Excel adds up names that match.'),
                 check('Ruth typed “Grocery” on one line and “Food” on the others. What happens?', ['Excel fixes it for her', 'That line is left out of the Food total', 'The whole log stops working'], 1, 'Excel only adds categories that match exactly. One odd name makes the Food total too low.'),
             ]),
        dict(app='excel', still=True, jump='Total it', goals=[1], title='Total the month and find what is left',
             what='A [formula] starts with an equals sign. It tells Excel what to work out.', make='three answers: total in, total out and left over.',
             start='A full month with no totals.', finish='2,260 in, 1,790 out, 470 left over.',
             slides=[
                 step('Write your guess first', ['Look down the [Money out] column.', 'On your worksheet, write what you think Ruth spent in March.'], 'a number on your worksheet. Any guess is fine.', None,
                      write='My guess for total money out:', notes='Guessing first makes the answer stick. Nobody needs to share.'),
                 step('Total the money in', ['Click cell [D21]. Type «=SUM(D2:D20)»', 'Press {Enter}.'], '«2,260» in cell D21.', log((18, 22), active='D21', formula='=SUM(D2:D20)', targets=[('D21', 'l')], extra={'D21': '2,260'}),
                      stuck=('It shows #NAME? or an error?', 'Click the cell and type it again: equals sign, SUM, then the part in parentheses with a colon in the middle.'), notes='Read it aloud as “equals sum, D2 through D20.” The colon means “through.”'),
                 step('Total the money out', ['Click cell [E21]. Type «=SUM(E2:E20)»', 'Press {Enter}.'], '«1,790» in cell E21.', log((18, 22), active='E21', formula='=SUM(E2:E20)', targets=[('E21', 'l')], extra={'D21': '2,260', 'E21': '1,790'}),
                      stuck=('A different number?', 'One amount is off. Check rows 15 to 20 against the big screen.'), notes='If a total is off, compare rows 15 to 20 first. Everything above was already filled in.'),
                 step('Find what is left', ['Click cell [E22]. Type «=D21-E21»', 'Press {Enter}.'], '«470» in cell E22.', log((18, 22), active='E22', formula='=D21-E21', targets=[('E22', 'l')], extra={'D21': '2,260', 'E21': '1,790', 'E22': '470'}),
                      notes='Money in minus money out. That one line answers the question most people have at the end of the month.'),
                 step('Watch the total update', ['Click cell [E15]. Type «202» and press {Enter}. Look at row 22.', 'Press {Ctrl} and {Z} together to put 102 back.'], '«370» left over, then «470» again.', log((15, 22), active='E15', targets=[('E15', 'l')], extra={'D21': '2,260', 'E15': '202', 'E21': '1,890', 'E22': '370'}),
                      stuck=('Still says 370?', 'Click [E15], type «102» and press {Enter}.'), notes='Formulas keep working. That is why we type a formula and not the answer.'),
                 check('Ruth has 2,260 in and 1,790 out. What does the 470 tell her?', ['What she spent', 'What was left after everything in the log', 'What she must save'], 1, 'Money in minus money out is what is left. It is only as true as the log, so a missing line makes it look bigger than it is.'),
             ]),
        dict(app='excel', still=True, jump='See where it goes', goals=[2], title='See where it goes',
             what='The small table to the right of the log adds up each category by itself.', make_label='You will find', make='Ruth’s biggest cost, and the costs that are easiest to change.',
             start='A long list of 19 lines.', finish='You can name the biggest category and show only the Fun lines.',
             slides=[
                 step('Find the category table', ['Look to the right of the log, at columns [G] and [H].', 'Find the biggest number between [H2] and [H8].'], 'Housing, «650». [All categories] says «1,790», the same as your total out.', cats(targets=['col:G', ('H2', 'l')]),
                      stuck=('All categories is not 1,790?', 'A category is spelled differently, or an amount is off. Check rows 15 to 20.'), notes='The two totals should match. If they do not, a category name is misspelled in rows 15 to 20.'),
                 step('Show only the Fun lines', ['Click the small arrow in cell [C1], next to Category.', 'Click [(Select All)] to clear the boxes. Click [Fun], then [OK].'], 'four lines: eating out twice, streaming TV and a photo app.', ('filter_list', dict(options=['Car', 'Food', 'Fun', 'Giving', 'Health'], chosen='Fun')),
                      stuck=('Nothing is showing?', 'Click the arrow in [C1] again, check [Fun], and click [OK].'), notes='Nothing is deleted. The other rows are only hidden for now.'),
                 step('Show everything again', ['Click the arrow in [C1] again.', 'Click [(Select All)], then [OK].'], 'all 19 lines are back.', ('filter_list', dict(options=['Car', 'Food', 'Fun', 'Giving', 'Health'], chosen='all')), notes='Check that every screen shows all the rows before you save.'),
                 step('Write what you notice', ['Which cost would be hardest for Ruth to change? Which would be easiest?', 'Write one of each on your worksheet.'], 'two costs written down.', None, write='Hardest to change, and easiest to change:',
                      notes='Rent and Medicare are hard to change. The photo app is easy, and Ruth forgot she had it. That comes back next week.'),
                 check('Where should Ruth look first if she wants an extra 15 a month?', ['Rent, because it is the biggest', 'The photo app she forgot about', 'Her prescriptions'], 1, 'The biggest cost is often the hardest to change. A small charge she does not use can stop today.'),
             ]),
    ],
    early=dict(app='excel', points=['Filter for [Food]. Count how many shopping trips Ruth made. Then show everything again.', 'In cell [H11], type «=H4/4» and press {Enter}. That is about what Ruth spends on food each week.', 'Change one amount. Say what will happen to row 22 before you press {Enter}. Then undo it.'],
               notes='Do these together if there is time. Food divided by four is 92.5. Clear H11 afterward.'),
    wrap=dict(steps=[save_and_close('excel', 'Money log')],
              show=['[Left over] in row 22 says 470.', 'You can point to the biggest category.', 'Money log is saved in [Money class].'],
              show_notes='A quick look at each screen is enough. Learners can show this before they close the file.',
              home='Take a blank money log. Track your own money for one week. It is yours, and we never collect it.', home_notes='Hand out the Do yours at home sheet and a printed blank log. Anyone with a flash drive can copy the blank Excel file from the course page.'),
    words=[('Cell', 'One box in Excel, named by its column and row, like A15.'), ('Category', 'The kind of cost, like Food or Car.'), ('Formula', 'Starts with an equals sign. Excel works out the answer.'), ('SUM', 'Adds a group of cells.'), ('Filter', 'Shows only the lines you pick. Nothing is deleted.')],
    ws_note='We use Ruth’s made-up numbers. Do not put your own money details on this page or on a class computer.',
    answer_note='Everyone types the same made-up figures, so every screen should show the same totals.',
    plan_scope='Today is the pre-test and one month of Ruth’s money. Budgeting starts next week. Do not ask learners for their own numbers.',
    bring=['Printed worksheets, home sheets and blank money logs', 'Paper copies of the pre-test, in case the internet is down', 'A flash drive with the Week 1 starter and finished files', 'Excel open once on each computer, so any first-time messages are out of the way'],
    quick=[('Finished answers', 'Money in 2,260. Money out 1,790. Left over 470. Housing 650, Food 370, Utilities 252, Health 210, Car 157, Fun 91, Giving 60.'), ('Total out is wrong', 'Check rows 15 to 20 first. The rest was already filled in.'), ('A category total is low', 'A category name is misspelled.'), ('Rows are missing', 'A filter is on. Click the arrow in C1, then [(Select All)] and [OK].')],
    done='You logged a full month and found out where the money went. Next week, we turn it into a budget.',
    home_sheet='''<p class="g-intro">This page is for you. It is optional, and nobody collects it.</p>
<h2>1. Pick a way to track</h2><p>Use the printed log, a notebook, or the blank Excel file from the course page, saved on your own computer or flash drive.</p>
<h2>2. Track for one week</h2><ul><li>Write each line the same day: date, what it was, category, amount.</li><li>Include cash and small charges.</li><li>Keep receipts in one envelope until you write them down.</li></ul>
<h2>3. Gather for next week</h2><p>Look for these at home. You don’t need to bring them.</p><ul class="g-tick"><li>Bills that come once or twice a year, like insurance or car taxes</li><li>Last month’s bank and card statements</li><li>Any charge you don’t recognize or forgot about</li></ul>
<h2>Keep it safe</h2><p>Don’t write account numbers or passwords in the log. Don’t save your own numbers on a class computer.</p>''',
)
WEEK['after'] = []

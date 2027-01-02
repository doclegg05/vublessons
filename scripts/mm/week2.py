"""Week 2: turn March into a budget in Excel, with yearly bills, actuals and a surprise."""
import ruth as R
from kit import APPS, bud, check, money, open_starter, ready, save_and_close, screen, step, tell

BLANK_TOTALS = ('C17', 'D17', 'C19', 'D19')
WANTS = ('B10', 'B11', 'B12', 'B13')
ACT = ('D3', 'D5', 'D9', 'D10')


def yearly(active, targets, formula=None, extra=None):
    cells = {'A1': 'Yearly bill', 'B1': 'Month due', 'C1': 'Amount', 'A5': 'Total for the year', 'A6': 'Set aside each month'}
    for i, (b, when, amt) in enumerate(R.YEARLY, 2):
        cells.update({f'A{i}': b, f'B{i}': when, f'C{i}': money(amt)})
    cells.update(extra or {})
    return ('sheet', dict(cells=cells, active=active, formula=formula, targets=targets, rows=(1, 2, 3, 4, 5, 6), widths=(3, 1.4, 1.2), book='Budget', tab='Yearly bills', tabs=['Budget', 'Yearly bills']))


def after(surprise, photo=15, eating=58, tv=18):
    """The totals once the actual column changes."""
    out = R.ACTUAL_OUT + surprise - (15 - photo) - (58 - eating) - (18 - tv)
    left = R.MONEY_IN - out
    neg = f'-{-left}' if left < 0 else str(left)
    return left, {'D14': money(surprise), 'D12': str(photo), 'D10': str(eating), 'D11': str(tv), 'D17': money(out), 'D19': neg,
                  'E14': f'-{surprise}' if surprise else '0', 'E12': str(15 - photo), 'E10': str(50 - eating), 'E11': str(18 - tv)}


assert [after(290)[0], after(400)[0], after(400, 0)[0], after(400, 0, 20)[0], after(400, 0, 20, 0)[0]] == [45, -65, -50, -12, 6]

WEEK = dict(
    title='A budget that works', apps=APPS, example_app='excel', open_minutes=10, ready_minutes=5, wrap_minutes=12, minutes=[24, 20, 25, 24],
    hero='Turn last month into a plan for next month.',
    scene=dict(head='Ruth’s next question', lines=['In March, 470 was left over.', 'By June, it was gone.', '“What did I forget?”']),
    hero_notes='Remind the class: Ruth had 2,260 in and 1,790 out. The answer today is yearly bills, set-asides and one surprise.',
    warm='What bill comes only once or twice a year at your house?',
    warm_notes='Take two or three answers. Expect insurance, car taxes, heating fuel and memberships. Nobody needs to name an amount.',
    goals=[
        dict(app='excel', short='Sort needs from wants', text='Mark each cost in a budget as a need or a want.', items='4'),
        dict(app='excel', short='Spread yearly bills over 12 months', text='Total the yearly bills and work out what to set aside each month.', items='5'),
        dict(app='excel', short='Compare the plan with what happened', text='Find the difference between planned and actual, and read what it means.', items='6'),
        dict(app='excel', short='Make room for a surprise', text='Change flexible costs until the budget is back above zero.', items='6'),
    ],
    goals_foot='We use Ruth’s numbers all day. Your own numbers stay private.',
    goals_notes='Read each goal aloud. A budget is a plan for the money, not a punishment.',
    outcomes=[
        'Each learner saves the file as Budget and marks rows 10 to 13 as Want.',
        'Each learner totals the yearly bills (420), divides by 12 (35), and types 35 in the Budget sheet, cell C15.',
        'Each learner enters four actual costs, fills the Difference column, and gets 378 planned and 335 actual left over.',
        'Each learner enters a 400 surprise (65 short), then lowers three wants until 6 is left.',
    ],
    ready=ready(2), before=[], after=[],
    parts=[
        dict(app='excel', jump='Needs and wants', goals=[0], title='Open the budget and sort needs from wants',
             what='A [budget] is a plan for next month’s money, made before you spend it.', make='your own copy of Ruth’s budget, with every cost sorted.',
             start='A starter file on the course page.', finish='A file named Budget. Rows 10 to 13 say Want.',
             slides=open_starter(2) + [
                 screen('Find your way around the budget', ['[Planned]: what Ruth expects each month.', '[Actual]: what March really cost.', '[Difference]: how far off the plan was.', 'The bottom of the screen has two sheets.'],
                        bud((1, 6), active='A2', targets=['C1', 'D1', 'E1', 'tab:Yearly bills'], hide=('D3', 'D5'), diff=False), 'The actual numbers come straight from last week’s March log. Point to the two sheet tabs at the bottom.'),
                 tell('A need keeps you housed, fed, safe and well.', ['[Need]: rent, power, food, medicine, insurance.', '[Want]: nice to have, and you could pause it.', 'Wants are allowed. They are just the first place to look when money is tight.'],
                      'Ask: is a phone a need or a want? For most people it is a need now, for doctors and family. The answer can differ from house to house.'),
                 step('Mark the first want', ['Click cell [B10], next to Eating out.', 'Type «Want» and press {Enter}.'], '«Want» in B10. The dark box moves down to B11.', bud((8, 13), active='B10', targets=['B10'], hide=('B11', 'B12', 'B13', 'D9', 'D10'), diff=False),
                      notes='Say each cell name aloud.'),
                 step('Mark the other wants', ['In [B11], type «Want» and press {Enter}.', 'Do the same in [B12] and [B13].'], '«Want» in rows 10, 11, 12 and 13.', bud((8, 13), active='B13', targets=[('B11', 'r'), ('B12', 'r')], hide=('D9', 'D10'), diff=False),
                      stuck=('Excel filled in the word for you?', 'That is fine. Press {Enter} to keep it.'), notes='Gifts are marked as a want here because Ruth can choose the amount. Someone may disagree. That is a good conversation.'),
                 check('Money is tight this month. Which cost can Ruth pause first?', ['Medicare supplement', 'Streaming TV', 'Electric'], 1, 'Streaming is a want. Pausing it harms nobody. Dropping insurance or power can cost far more later.'),
             ]),
        dict(app='excel', still=True, jump='Yearly bills', goals=[1], title='Spread the yearly bills',
             what='A [set-aside] is money you save each month for a bill that is coming.', make='one monthly number that covers three yearly bills.',
             start='Three bills with no total.', finish='35 a month in the budget, in cell C15.',
             slides=[
                 step('Open the second sheet', ['Look at the very bottom left of the window.', 'Click [Yearly bills].'], 'three bills: renters insurance, car registration and car property tax.', yearly('A1', ['tab:Yearly bills']),
                      stuck=('No sheet names at the bottom?', 'Click the square button at the top right to make the window bigger.'), notes='One file can hold more than one sheet. The amounts are made up for practice.'),
                 step('Write your guess first', ['Look at the three amounts: 180, 72 and 168.', 'On your worksheet, guess what Ruth should save each month.'], 'a number on your worksheet. Any guess is fine.', None, write='My guess for the monthly set-aside:', notes='Nobody needs to share.'),
                 step('Total the year', ['Click cell [C5]. Type «=SUM(C2:C4)»', 'Press {Enter}.'], '«420» in cell C5.', yearly('C5', [('C5', 'l')], formula='=SUM(C2:C4)', extra={'C5': '420'}),
                      stuck=('An error?', 'Type it again: equals sign, SUM, then C2 colon C4 in parentheses.'), notes='This is the same SUM as last week, on a shorter list.'),
                 step('Divide by 12 months', ['Click cell [C6]. Type «=C5/12»', 'Press {Enter}.'], '«35» in cell C6.', yearly('C6', [('C6', 'l')], formula='=C5/12', extra={'C5': '420', 'C6': '35'}),
                      stuck=('Where is the divide key?', 'It is the slash, on the same key as the question mark.'), notes='The slash means divide. 35 a month feels much smaller than 180 in January.'),
                 step('Put it in the budget', ['At the bottom, click [Budget]. Click cell [C15], next to Yearly bills.', 'Type «35» and press {Enter}.'], '«35» in row 15 under Planned.', bud((11, 16), active='C15', targets=['tab:Budget', ('C15', 'l')], diff=False), notes='Now the yearly bills have a place in every month.'),
                 check('A 240 bill comes every January. What should Ruth set aside each month?', ['20', '24', '240'], 0, '240 divided by 12 months is 20. In January, the money is already there.'),
             ]),
        dict(app='excel', still=True, jump='Plan and actual', goals=[2], title='Compare the plan with March',
             what='Excel can copy one formula down a whole column.', make='a Difference column and two totals.',
             start='Four actual costs are missing.', finish='378 left in the plan, 335 left in March.',
             slides=[
                 step('Add two actual costs', ['Click [D3], next to Electric. Type «142» and press {Enter}.', 'Click [D5], next to Groceries. Type «370» and press {Enter}.'], '«142» in D3 and «370» in D5.', bud((1, 7), active='D5', targets=[('D3', 'l'), ('D5', 'l')], diff=False), notes='These come from the March log. Groceries is the Food total.'),
                 step('Add two more', ['Click [D9], next to Gas. Type «73» and press {Enter}.', 'In [D10], next to Eating out, type «58» and press {Enter}.'], '«73» in D9 and «58» in D10.', bud((7, 12), active='D10', targets=[('D9', 'r'), ('D10', 'r')], diff=False), notes='Gas was 38 and 35 in March. Eating out was 27 and 31.'),
                 step('Find the first difference', ['Click cell [E2]. Type «=C2-D2»', 'Press {Enter}.'], '«0» in E2. Rent was exactly as planned.', bud((1, 6), active='E2', formula='=C2-D2', targets=[('E2', 'l')], diff=False, extra={'E2': '0'}), notes='Planned minus actual. Zero means right on plan.'),
                 step('Copy it down', ['Click [E2] again. Hold {Shift} and click [E16].', 'Press {Ctrl} and {D} together.'], 'numbers from E2 down to E16. Groceries says «-30».', bud((1, 7), active='E2', formula='=C2-D2', targets=[('E2', 'l')]),
                      stuck=('Nothing filled in?', 'Click [E2] once more. Keep {Shift} down while you click [E16]. Let go, then press {Ctrl} and {D}.'), notes='D is for down. Shift and click picks every cell from E2 to E16. If someone knows the small square in the corner, that can work too, but it may fill rows 17 to 19.'),
                 tell('Read the Difference column.', ['[Zero]: exactly as planned.', 'A [plain number]: under the plan. Gas shows 7, so Ruth spent 7 less.', 'A [minus sign]: over the plan. Groceries shows -30, so she spent 30 more.'], 'Ask: which three rows are over? Electric is 12 over, Groceries is 30 over and Eating out is 8 over.'),
                 step('Total the plan and March', ['Click [C17]. Type «=SUM(C2:C16)» and press {Enter}.', 'Click [D17]. Type «=SUM(D2:D16)» and press {Enter}.'], '«1,882» in C17 and «1,925» in D17.', bud((14, 19), active='D17', formula='=SUM(D2:D16)', targets=[('C17', 'l'), ('D17', 'r')], hide=('C19', 'D19')),
                      stuck=('A different total?', 'Check D3, D5, D9, D10 and C15. The rest was already filled in.'), notes='March is higher than last week’s 1,790 because the budget also sets aside 35 for yearly bills and 100 for savings.'),
                 step('Find what is left', ['Click [C19]. Type «=C18-C17» and press {Enter}.', 'Click [D19]. Type «=D18-D17» and press {Enter}.'], '«378» in C19 and «335» in D19.', bud((14, 19), active='D19', formula='=D18-D17', targets=[('C19', 'l'), ('D19', 'r')]), notes='Money in minus total out, the same as last week.'),
                 check('Groceries: planned 340, actual 370. What does -30 mean?', ['Ruth spent 30 less than planned', 'Ruth spent 30 more than planned', 'The formula is broken'], 1, 'Planned minus actual is below zero, so she went over by 30. She can raise the plan or look for savings.'),
             ]),
        dict(app='excel', still=True, jump='A surprise', goals=[3], title='Handle a surprise',
             what='A budget lets you try a change before you make it.', make='a budget that covers a 400 car repair.',
             start='335 left over, and then the car breaks down.', finish='6 left over, with every need still paid.',
             slides=[
                 step('Try a 290 repair', ['Click [D14], next to Surprise bill. Type «290» and press {Enter}.', 'Look at [D19].'], '«45» left over. Ruth can cover it.', bud((14, 19), active='D14', targets=[('D14', 'l'), ('D19', 'l')], extra=after(290)[1]), notes='Before pressing Enter, ask the class to guess what will be left.'),
                 step('Now it costs 400', ['Click [D14] again. Type «400» and press {Enter}.', 'Look at [D19].'], '«-65». Ruth is 65 short.', bud((14, 19), active='D14', targets=[('D14', 'l'), ('D19', 'l')], extra=after(400)[1]), notes='The minus sign means the money ran out. Now we look for 65.'),
                 step('What does the photo app cost?', ['Click cell [G2], an empty box to the right. Type «=D12*12»', 'Press {Enter}.'], '«180». That is what the forgotten app costs in a year.', None, card=['Photo app: 15 a month', '15 × 12 months = 180 a year'], card_head='A small charge, all year',
                      stuck=('Where is the star?', 'Hold {Shift} and press the {8} key.'), notes='The star means multiply. Ruth forgot she had this app.'),
                 step('Cancel the photo app', ['Click [D12], next to Photo app. Type «0» and press {Enter}.', 'Look at [D19].'], '«-50». Better, but still short. [G2] is now «0» too: no app, no yearly cost.', bud((12, 19), active='D12', targets=[('D12', 'l'), ('D19', 'l')], extra=after(400, 0)[1]), notes='On a real account, she would cancel in the app store or call the company, then check next month’s statement.'),
                 step('Eat out less this month', ['Click [D10], next to Eating out. Type «20» and press {Enter}.', 'Look at [D19].'], '«-12». Almost there.', bud((7, 13), active='D10', targets=[('D10', 'l')], extra=after(400, 0, 20)[1]), notes='She does not have to give it up. She has one lunch out instead of two.'),
                 step('Pause streaming for a month', ['Click [D11], next to Streaming TV. Type «0» and press {Enter}.', 'Look at [D19].'], '«6» left over. Every need is still paid.', bud((8, 14), active='D11', targets=[('D11', 'l')], extra=after(400, 0, 20, 0)[1]),
                      stuck=('A different number?', 'Check D10 is 20, D11 is 0, D12 is 0 and D14 is 400.'), notes='Three wants covered the gap. No need was touched. Ask what else Ruth could have done: use savings, or ask the shop about payments.'),
                 step('Write your own idea', ['Think of one small charge a person could forget about.', 'Write it on your worksheet. No amounts needed.'], 'one idea on your worksheet.', None, write='A charge people forget about:', notes='Apps, free trials that turned into charges, extra insurance on a phone, a gym. Share only if you want to.'),
                 check('What did Ruth change to cover the repair?', ['Her needs', 'Her wants', 'Her income'], 1, 'She lowered three wants and left every need alone. That is why we sorted them first.'),
             ]),
    ],
    early=dict(app='excel', points=['Raise the grocery plan to «370» in [C5]. Say what will happen to [C19] before you press {Enter}.', 'Ruth’s rent goes up 25 next year. Type «675» in [C2]. Can the plan still hold?', 'Click [Yearly bills]. Ask the class for one more yearly bill. Where would it go?'],
               notes='Do these together if there is time. With groceries at 370 the plan has 348 left. With rent at 675 as well, 323.'),
    wrap=dict(steps=[save_and_close('excel', 'Budget')], show=['Rows 10 to 13 say Want.', 'Yearly bills has 35 a month.', '[Left over] is above zero with a 400 repair.'],
              show_notes='A quick look at each screen is enough. The saved file shows the repair month. The finished copy in the instructor guide shows the budget before the repair.',
              home='Take a blank budget. Start with your needs, then your yearly bills. It is yours, and we never collect it.', home_notes='Hand out the Do yours at home sheet and a printed blank budget. For next week, ask people to look at home for where their papers are kept. They do not bring them.'),
    words=[('Budget', 'A plan for the money, made before you spend it.'), ('Need', 'A cost that keeps you housed, fed, safe and well.'), ('Want', 'Nice to have. You could pause it.'), ('Set-aside', 'Money saved each month for a bill that is coming.'), ('Actual', 'What really happened, next to what you planned.')],
    ws_note='We use Ruth’s made-up numbers. Do not put your own money details on this page or on a class computer.',
    answer_note='Everyone types the same made-up figures, so every screen should show the same totals.',
    plan_scope='Today is one budget for one person. Investing, credit scores and debt plans are not part of this course. The Financial Readiness course on the same website covers more of those topics.',
    bring=['Printed worksheets, home sheets and blank budgets', 'A flash drive with the Week 2 starter and finished files', 'A calculator, for anyone who wants to check Excel'],
    quick=[('Finished answers', 'Yearly bills 420, or 35 a month. Planned: 1,882 out, 378 left. Actual: 1,925 out, 335 left.'), ('The repair', '290 leaves 45. 400 is 65 short. Photo app at 0: 50 short. Eating out at 20: 12 short. Streaming at 0: 6 left.'), ('Why 335 and not 470?', 'Last week had no set-asides. The budget adds 35 for yearly bills and 100 for savings.'), ('Totals are wrong', 'Check D3, D5, D9, D10 and C15. Everything else was filled in.')],
    done='You built a budget that survives a surprise. Next week, we make a list of where everything is, so your family can find it.',
    home_sheet='''<p class="g-intro">This page is for you. It is optional, and nobody collects it.</p>
<h2>1. Start with needs</h2><p>Use the printed budget or the blank Excel file, saved on your own computer or flash drive. Fill in housing, power, food, medicine and insurance first.</p>
<h2>2. Add the yearly bills</h2><p>List every bill that comes once or twice a year. Add them up and divide by 12. That is your monthly set-aside.</p>
<h2>3. Look for one forgotten charge</h2><p>Read last month’s bank and card statements. Circle anything you don’t recognize or no longer use.</p>
<h2>4. Look around for next week</h2><p>Just notice where these are. You don’t need to bring them.</p><ul class="g-tick"><li>Insurance policies</li><li>Birth certificate, marriage and military papers</li><li>Car title and deed or lease</li><li>A will, if you have one</li></ul>
<h2>Keep it safe</h2><p>Don’t write account numbers or passwords in the budget. Don’t save your own numbers on a class computer.</p>''',
)

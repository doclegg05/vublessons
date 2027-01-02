"""Ruth Dawson, the made-up retiree in every week. Every figure and name in the course comes from here."""

NAME = 'Ruth Dawson'
FULL = 'Dawson, Ruth Ellen'
STREET = '12 Sample Street'
CITY = 'Beckley, WV 25801'
BORN = '04/12/1955'
PHONE = '304-555-0112'
KAREN = dict(name='Karen Mills', role='daughter', street='40 Sample Lane', city='Beckley, WV 25801', phone='304-555-0148')
DAVID = dict(name='David Dawson', role='son', street='7 Example Road', city='Columbus, OH 43004', phone='614-555-0163')

# Week 1: March. (day, what it was, category, money in, money out)
LOG = [
    (1, 'Pension', 'Income', 620, None), (1, 'Rent', 'Housing', None, 650), (3, 'Social Security', 'Income', 1640, None),
    (3, 'Electric', 'Utilities', None, 142), (5, 'Groceries', 'Food', None, 96), (6, 'Phone and internet', 'Utilities', None, 110),
    (8, 'Car insurance', 'Car', None, 84), (9, 'Gas', 'Car', None, 38), (11, 'Prescriptions', 'Health', None, 45),
    (12, 'Groceries', 'Food', None, 88), (14, 'Eating out', 'Fun', None, 27), (16, 'Streaming TV', 'Fun', None, 18),
    (18, 'Photo app', 'Fun', None, 15),
    # The class types these six, rows 15 to 20.
    (19, 'Groceries', 'Food', None, 102), (21, 'Gifts', 'Giving', None, 60), (23, 'Gas', 'Car', None, 35),
    (25, 'Eating out', 'Fun', None, 31), (26, 'Groceries', 'Food', None, 84), (28, 'Medicare supplement', 'Health', None, 165),
]
TYPED_FROM = 13  # index of the first line the class types
CATEGORIES = ['Housing', 'Utilities', 'Food', 'Health', 'Car', 'Fun', 'Giving']
MONEY_IN = sum(r[3] or 0 for r in LOG)
MONEY_OUT = sum(r[4] or 0 for r in LOG)
LEFT = MONEY_IN - MONEY_OUT
BY_CATEGORY = {c: sum(r[4] or 0 for r in LOG if r[2] == c) for c in CATEGORIES}

# Week 2: April's plan beside March's actual. (item, need or want, planned, actual)
BUDGET = [
    ('Rent', 'Need', 650, 650), ('Electric', 'Need', 130, 142), ('Phone and internet', 'Need', 110, 110),
    ('Groceries', 'Need', 340, 370), ('Medicare supplement', 'Need', 165, 165), ('Prescriptions', 'Need', 45, 45),
    ('Car insurance', 'Need', 84, 84), ('Gas', 'Need', 80, 73), ('Eating out', 'Want', 50, 58),
    ('Streaming TV', 'Want', 18, 18), ('Photo app', 'Want', 15, 15), ('Gifts', 'Want', 60, 60),
    ('Surprise bill', '', 0, 0), ('Yearly bills', 'Need', 35, 35), ('Savings', '', 100, 100),
]
YEARLY = [('Renters insurance', 'January', 180), ('Car registration and inspection', 'June', 72), ('Car property tax', 'September', 168)]
PLANNED_OUT = sum(r[2] for r in BUDGET)
ACTUAL_OUT = sum(r[3] for r in BUDGET)
PLANNED_LEFT = MONEY_IN - PLANNED_OUT
ACTUAL_LEFT = MONEY_IN - ACTUAL_OUT
YEARLY_TOTAL = sum(r[2] for r in YEARLY)

assert (MONEY_IN, MONEY_OUT, LEFT) == (2260, 1790, 470)
assert BY_CATEGORY == dict(Housing=650, Utilities=252, Food=370, Health=210, Car=157, Fun=91, Giving=60)
assert (PLANNED_OUT, ACTUAL_OUT, PLANNED_LEFT, ACTUAL_LEFT) == (1882, 1925, 378, 335)
assert YEARLY_TOTAL == 420 and YEARLY_TOTAL / 12 == 35
assert ACTUAL_OUT - 135 == MONEY_OUT  # March's log is the budget without the two set-asides

# Week 3: the tables in "Where everything is". A row marked with True is typed by the class.
WHERE = [
    ('Accounts', ['What it is', 'Where it is', 'Note'], [
        (['Checking', 'Sample Community Bank', 'Statements: blue folder'], False),
        (['Savings', 'Sample Community Bank', 'For surprises'], False),
        (['Credit card', 'Example Card Company', 'Paid in full each month'], True)]),
    ('Bills', ['Bill', 'Due', 'How it is paid'], [
        (['Rent', '1st', 'Check by mail'], False),
        (['Phone and internet', '6th', 'Automatic, from checking'], False),
        (['Electric', '3rd', 'Automatic, from checking'], True),
        (['Medicare supplement', '28th', 'Automatic, from checking'], True)]),
    ('Insurance', ['Kind', 'Company', 'Where the policy is'], [
        (['Medicare supplement', 'Example Health Plan', 'Blue folder'], False),
        (['Car', 'Sample Mutual', 'Glove box and blue folder'], False),
        (['Life insurance', 'Old Sample Life', 'Metal box, hall closet'], True)]),
    ('Beneficiaries', ['Account or policy', 'Who is named now', 'Still right?'], [
        (['Savings', 'Karen and David', 'Yes'], False),
        (['Life insurance', 'Helen, my sister', 'No. Ask for a change form.'], True)]),
    ('Papers', ['Paper', 'Where it is'], [
        (['Birth certificate', 'Metal box, hall closet'], False),
        (['Car title', 'Metal box, hall closet'], False),
        (['Will', 'Metal box, hall closet'], True)]),
    ('People to call', ['Name', 'Who they are', 'Phone'], [
        (['Karen Mills', 'Daughter', '304-555-0148'], False),
        (['David Dawson', 'Son, in Ohio', '614-555-0163'], True)]),
]
# Whole rows the class adds to the page in Week 3. The starter does not have them. The finished copy does.
WHERE_ADDED = {'Papers': ['Marriage certificate', 'Metal box, hall closet'], 'People to call': ['Dr. Sample', 'Doctor', '304-555-0170']}

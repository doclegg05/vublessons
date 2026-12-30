"""Week 4: compare the West Virginia medical forms, read the hard part together, then practice on Ruth's form."""
import official as O
import practice as P
import ruth as R
from kit import APPS, PASS, check, close_practice, open_practice, read, ready, step, tell


def form(section, title, rows, targets, button='Next section'):
    return ('practice', dict(section=f'Section {section} of 8', title=title, rows=rows, targets=targets, form='medical', button=button))


KAREN, DAVID = R.KAREN, R.DAVID
WEEK = dict(
    title='Your medical wishes', apps=APPS, example_app='form', open_minutes=10, ready_minutes=5, wrap_minutes=12, minutes=[20, 16, 24, 18, 15],
    hero='Decide who speaks for you, and what they should know.',
    scene=dict(head='Ruth’s question', lines=['Her friend Betty had a stroke.', 'Betty’s children did not agree on her care.', '“I don’t want my kids to guess.”']),
    hero_notes='Say this first, slowly: today can be hard. ' + PASS + ' If someone steps out, check on them quietly.',
    warm='Who do you call first when you need help?',
    warm_notes='This can be light: a neighbor, a sister, a friend. Do not ask about illness or loss. Passing is fine.',
    goals=[
        dict(app='paper', short='Tell the three medical forms apart', text='Match the living will, the medical power of attorney and the combined form to what each one does.', items='10, 11'),
        dict(app='paper', short='Explain what the living will refuses', text='Say in plain words which treatments the printed living will wording refuses, and when it applies.', items='12'),
        dict(app='form', short='Fill in every part of a practice form', text='Fill in each section of the practice form with Ruth’s made-up answers.', items='13'),
        dict(app='paper', short='Pick two proper witnesses', text='Sort people into who can and who cannot witness a medical form.', items='14'),
    ],
    goals_foot='You may pass, step out, or choose none of these forms.',
    goals_notes='Read each goal aloud. Say again that nobody has to choose a form, today or ever.',
    outcomes=[
        'Each learner can say which form names a person, which one speaks for a dying patient, and which one does both.',
        'The class reads the refusal wording aloud and can list the four treatments it refuses.',
        'Each learner completes Sections 1 to 3 of the practice form with Ruth’s answers.',
        'Each learner completes Sections 4 to 7 and can say why the signature lines are locked.',
        'The class sorts eight people correctly and each learner has the blank official forms, or has passed on them.',
    ],
    ready=ready(4), before=[], after=[],
    parts=[
        dict(app='paper', jump='Three forms', goals=[0], title='Compare the three forms',
             what='An [advance directive] is a form that speaks for you when you are too sick to speak.', make_label='You will use', make='the handout “Compare the medical forms.”',
             start='Three forms with similar names.', finish='You can say what each one is for.',
             slides=[
                 tell('Three choices, plus one more: none.', ['[Living will]: tells doctors what you want if you are dying and cannot speak.', '[Medical power of attorney]: names a person to decide when you cannot.', '[Combined form]: does both in one form.', '[None]: also a choice. You can decide later.'],
                      'Hold up each blank form as you name it. All three come free from the West Virginia Center for End-of-Life Care. Nobody needs a lawyer to fill one in.'),
                 step('Mark your handout', ['On “Compare the medical forms,” find the row [Names a person to decide].', 'Circle the two forms that do this.'], 'circles on [Medical power of attorney] and [Combined form].', None, card=['Living will: no', 'Medical power of attorney: yes', 'Combined form: yes'], card_head='Names a person?', notes='Do each row of the handout together: read it, answer it, circle it.'),
                 step('Find when each one works', ['Find the row [When it works].', 'Underline the words “cannot decide.”'], 'those words under all three forms.', None, card=['Living will: you are dying and cannot decide.', 'Medical power of attorney: you cannot decide.', 'Combined: each part follows its own rule.'], card_head='When does it work?', notes='If a person gets better and can decide again, they are back in charge. No form takes away your voice while you can use it.'),
                 tell('You stay in charge.', ['While you can decide, [you] decide. The forms wait.', 'Your representative must follow what you wrote.', 'You can change your mind and make a new form.'],
                      'A medical power of attorney covers health care only. It does not give anyone your money. That form is next week.'),
                 check('Ruth breaks her hip. She is awake and can talk. Who decides about surgery?', ['Karen, her representative', 'Ruth', 'The living will'], 1, 'Ruth can speak for herself, so she decides. The forms only step in when she cannot.'),
                 check('Which form names a person but has no printed living will wording?', ['Living will', 'Combined form', 'Medical power of attorney'], 2, 'The medical power of attorney names a person. It does not include the printed refusal we read next.'),
                 tell('Other papers you may hear about.', ['[POST] and [DNR] are medical orders. You fill those out with your doctor or health care provider, not in class.', '[VA Form 10-0137] is the VA’s own advance directive. Ask your VA clinic about it.'],
                      'Keep this short. If someone has a POST form or DNR card already, tell them to talk with their provider before changing anything.'),
             ]),
        dict(app='paper', still=True, jump='Read together', goals=[1], title='Read the hard part together',
             what='The living will and the combined form have this wording [already printed]. There is no box to check.', make_label='You will read', make='what the form refuses, before you fill in anything.',
             start='A long paragraph in small print.', finish='You can say it in your own words.',
             slides=[
                 tell('Take your time with this part.', ['We read it out loud, then say it in plain words.', 'You can listen, read along, or step out.', 'Ruth’s choice is only an example.'], 'Ask who would like to read. If nobody does, you read. Pause after each slide.'),
                 read('When it applies', [O.TERMINAL[0]], 'Plain words: a doctor examined me and says I am dying, I cannot speak for myself, and treatment would only stretch out the dying. All three must be true.', foot='In plain words: I am dying, and I cannot speak for myself.'),
                 read('What it refuses', [O.TERMINAL[1]], 'Point to each one: CPR, breathing machine, dialysis, food and fluids by tube or IV.', foot='In plain words: no CPR, breathing machine, dialysis or tube feeding.'),
                 read('What it still allows', [O.TERMINAL[2]], 'Comfort care does not stop. Pain medicine does not stop. Food and drink by mouth are still offered.', foot='In plain words: comfort, pain medicine, and food by mouth.'),
                 step('Say it in your own words', ['Talk with the person next to you, or think quietly.', 'On your worksheet, list what the form refuses.'], 'four things: CPR, breathing machine, dialysis, tube feeding.', None, write='This wording refuses:', notes='Read the four out loud so nobody has to ask. Not writing it down is fine.'),
                 check('Someone wants a person to speak for them, but does not agree with this wording. Which form fits better?', ['The combined form, unsigned', 'The medical power of attorney', 'The living will'], 1, 'It names a person without the printed refusal. They can also talk with their doctor before choosing.'),
             ]),
        dict(app='form', jump='Practice: who', goals=[2], title='Fill in who decides and who Ruth is',
             what='The practice form follows the official combined form. Everything on it is about Ruth.', make='Sections 1, 2 and 3 of the practice form.',
             start='An empty practice form.', finish='Karen is named, with David as the backup.',
             slides=open_practice(4, 'medical') + [
                 tell('How the practice form works.', ['The green words say what to [type].', 'Type about [Ruth] only. Never about yourself.', 'Nothing is saved or sent. A refresh clears it.', 'The signature lines are locked.'], 'Point to each on the big screen. Show the red bar.'),
                 tell('Who makes a good representative?', ['Someone who will follow [your] wishes, not their own.', 'Someone who can stay calm and speak up.', 'Someone doctors can reach by phone.', '[Not] your doctor. Not staff where you get care, unless you are related.'], 'The last point is a state rule. A doctor who treats you cannot serve, even if related. The operator of a care facility you use cannot either. Ask the person first: it should never be a surprise.'),
                 step('Name Karen', ['Click the first box. Type Ruth’s name and address, then press {Tab}.', 'Fill in Karen’s name, address and phone from the green words.'], 'four boxes filled in, with Karen as representative.', form(1, 'Who decides', [('field', 'I (your name and address)', f'{R.NAME}, {R.STREET}…'), ('field', 'Representative: name', KAREN['name']), ('field', 'Address', f"{KAREN['street']}, Beckley"), ('field', 'Phone', KAREN['phone'])], ['1', '2']),
                      notes='Name one person only. Two names on this line can cause confusion in an emergency.'),
                 step('Name David as the backup', ['Scroll down. Fill in David’s name, address and phone.', 'Click [Next section].'], '[Section 2 of 8], The registry.', form(1, 'Who decides', [('field', 'Successor: name', DAVID['name']), ('field', 'Address', f"{DAVID['street']}, Columbus"), ('field', 'Phone', DAVID['phone'])], ['1', 'button']), notes='Successor means backup. David steps in only if Karen cannot or will not serve.'),
                 check('Karen and David both want to decide together. What does the form say?', ['Write both names on the first line', 'Name one person, and the other as backup', 'Let the doctor pick'], 1, 'The form asks for only one name on each line. The backup steps in if the first person cannot serve.'),
                 step('Choose about the registry', ['Read the box together. Click [YES, I OPT IN].', 'Click [Next section].'], '[Section 3 of 8], About Ruth.', form(2, 'The registry', [('chosen', 'YES, I OPT IN', ''), ('choice', 'NO, I DON’T OPT IN', '')], ['1', 'button']), notes='Ruth says yes. It is her choice. Someone who marks no still has a valid form. We cover the registry next week.'),
                 step('Fill in Ruth’s name and address', ['Click the first box. Type «Dawson, Ruth Ellen» and press {Tab}.', 'Fill in the address, city and birth date from the green words.'], 'four boxes filled in. The last name comes first.', form(3, 'About Ruth', [('field', 'Full name', R.FULL), ('field', 'Address', R.STREET), ('field', 'City, state, ZIP', R.CITY), ('field', 'Date of birth', R.BORN)], ['1', '2']),
                      stuck=('Typed in the wrong box?', 'Click the box, press {Ctrl} and {A} together, and type it again.'), notes='On the real form, the last name goes first here. The hospital uses this part to find the right person.'),
                 step('Finish Section 3', ['Leave the Social Security box alone. Under Sex, click [F].', 'Click [Next section].'], '[Section 4 of 8], In a terminal condition.', form(3, 'About Ruth', [('locked', 'Last 4 digits of SSN', '0 0 0 0'), ('choice', 'M', ''), ('chosen', 'F', '')], ['3', 'button']), notes='The real form asks for the last four digits. People write that on paper, never on a class computer.'),
             ]),
        dict(app='form', still=True, jump='Practice: wishes', goals=[2, 1], title='Fill in Ruth’s wishes',
             what='Now you know what the printed words mean. The rest is Ruth’s own words.', make='Sections 4 to 7 of the practice form.',
             start='The people are named.', finish='A finished practice form, not signed.',
             slides=[
                 step('Find the part we read', ['Look at the box [On the official form]. It is the part we read together.', 'There is nothing to fill in. Click [Next section].'], '[Section 5 of 8], Other wishes.', form(4, 'In a terminal condition', [('text', 'Signing refuses CPR, a breathing machine, dialysis and tube feeding when I am dying and cannot speak.', '')], ['1', 'button']), notes='Say it once more: signing the form means agreeing to this part.'),
                 step('Add Ruth’s other wishes', ['Click the box. Type «' + P.WISHES + '»', 'Click [Next section].'], '[Section 6 of 8], Not in a terminal condition.', form(5, 'Other wishes', [('field', 'Section 2: special directives', 'Organ donation: yes. Funeral: …')], ['1', 'button']), notes='Ruth’s choice, not advice. This part can stay blank. Blank does not mean yes or no.'),
                 step('Add one wish if she might recover', ['Click the box. Type «' + P.MAY_RECOVER + '»', 'Click [Next section].'], '[Section 7 of 8], Statements and signatures.', form(6, 'Not in a terminal condition', [('field', 'Section 3: special directives', 'If doctors think I may get better…')], ['1', 'button']), notes='This section is for an illness or injury a person might get over. It is a good one to talk about with a doctor before writing.'),
                 step('Read the signature page', ['Read the witness box. Find the locked witness lines.', 'Click [Next section].'], '[Finished], and “Every practice box is filled in.”', form(7, 'Statements and signatures', [('locked', 'Signature of the principal', 'Not signed'), ('locked', 'Witness 1', 'Not signed'), ('locked', 'Notary public', 'Not notarized')], ['2', 'button']), stuck=('It says boxes are still empty?', 'That is fine for practice. Use [Go to] at the top to find an empty one.'), notes='The box also says Ruth wants family, doctors and courts to follow Karen’s choices. On the real form, the person signs in front of two witnesses. Then the signer and both witnesses go before the notary.'),
                 step('Print it, if you want a copy', ['Click [Print the practice form].', 'In the print box, click [Print]. Or click [Cancel].'], 'a red warning at the top of every printed page.', None, card=['PRACTICE FORM. NOT VALID. DO NOT SIGN.', 'It is a study copy. Write notes on it.'], card_head='Every page says', notes='Printing is optional. Some people like a filled-in example beside the blank form at home.'),
                 check('Ruth leaves Section 2 blank on the real form. What does that mean?', ['The form is not valid', 'She refuses everything', 'She gave no extra instructions'], 2, 'The form says so: leaving it blank does not mean she wants or refuses any treatment. Her representative decides from what they know of her.'),
             ]),
        dict(app='paper', jump='Witnesses', goals=[3], title='Choose witnesses and pick up blank forms',
             what='Two witnesses sign the medical form. A [notary] then checks everyone’s ID and adds a stamp.', make_label='You will use', make='the handout “Who can witness?”',
             start='A list of people Ruth knows.', finish='Two good witnesses, and the blank official forms if you want them.',
             slides=[
                 tell('A witness must be an adult who is not…', ['related to you by blood or marriage', 'named in your will, or due part of your estate', 'paying for your medical care', 'your doctor, representative or backup'], 'One more: the person who signed the form for you, if you could not sign. The official wording is on the handout.'),
                 step('Sort the first four', ['Read each name on the card together.', 'On the handout, write [yes] or [no] beside each one.'], 'only the neighbor is a yes.', None, card=['Karen, her daughter', 'Mr. Lee, a neighbor', 'Dr. Sample, her doctor', 'Tom’s brother (Ruth’s brother-in-law)'], card_head='Can they witness?', notes='Karen is family and the representative: no. Mr. Lee: yes. Her attending doctor: no. Tom’s brother is related by marriage: no.'),
                 step('Sort four more', ['Read each name on the card together.', 'Write [yes] or [no] beside each one.'], 'only the classmate is a yes.', None, card=['A classmate from this course', 'A friend named in her will', 'Her 17-year-old helper', 'David, the backup'], card_head='Can they witness?', notes='Classmate: yes, if none of the rules apply. Friend in the will: no. Under 18: no. David: no.'),
                 check('Ruth needs two witnesses. Which pair works?', ['Karen and David', 'Mr. Lee and a classmate', 'Mr. Lee and Dr. Sample'], 1, 'Neither one is family, named in her will, paying for her care, or part of her medical care.'),
                 step('Pick up the official forms', ['Take one of each blank form, or take none.', 'Do not sign or date anything yet.'], 'up to three blank forms from the WV Center for End-of-Life Care.', None, card=['Living Will', 'Medical Power of Attorney', 'Combined Medical Power of Attorney and Living Will'], card_head='Three blank forms, and none is fine', notes='Hand out all three so nobody has to say which one they want. The same forms are at wvendoflife.org, and free by phone at 304-293-0695.'),
             ]),
    ],
    early=dict(app='paper', points=['Read the Frequently Asked Questions page that comes with the official form. Pick one to read aloud.', 'As a class, list good questions to ask a person before naming them.', 'Think of two people who could witness for you. You don’t have to say who.'],
               notes='Good questions: Will you follow my wishes even if you disagree? Can you get here quickly? Can you talk to doctors? Do you want this job?'),
    wrap=dict(steps=[close_practice('medical')], show=['You can name the three medical forms.', 'You can say what the living will wording refuses.', 'You can pick two people who could witness.'],
              show_notes='Ask the class to answer together. Do not ask anyone what they plan to choose.',
              home='Read one form at home. Talk with the person you might name. Fill in only what you are sure of, and [do not sign].', home_notes='Hand out the Do yours at home sheet. We sign at the end of Week 6. Thank the class. This is hard work, and they did it.'),
    words=[('Advance directive', 'A form that speaks for you when you are too sick to speak.'), ('Living will', 'Says what you want if you are dying and cannot speak.'), ('Medical power of attorney', 'Names a person to make health care decisions when you cannot.'), ('Representative', 'The person you name for medical decisions.'), ('Successor', 'The backup person.'), ('Principal', 'The person whose form it is.'), ('Notary', 'A person the state allows to check ID and watch people sign.')],
    ws_note='Everything on this page is about Ruth, who is not real. ' + PASS,
    answer_note='Ruth’s choices are examples, not advice. Never tell a learner which form to choose or what to write on it.',
    plan_scope='Today explains the forms and practices on a made-up person. Do not give medical or legal advice. Send medical questions to a doctor and legal questions to an attorney or legal aid.',
    bring=['Printed worksheets, home sheets, “Compare the medical forms” and “Who can witness?”', 'Blank official forms, all three, one set for each learner and two spare sets', 'Tissues and water', 'The phone number for the WV Center for End-of-Life Care: 304-293-0695', 'A quiet place where someone can step out'],
    quick=[('“Which one should I pick?”', '“I can’t choose for you. Read the handout, and talk with your doctor or family.”'), ('“Can I cross out the part I don’t like?”', 'Do not advise it. Suggest the medical power of attorney, their doctor, or a call to the Center.'), ('“I already have one.”', 'Good. Check that the names and phone numbers are still right.'), ('Someone is upset', 'Pause. Offer the quiet place. The class can go on to the witness activity.'), ('Someone lives or gets care in another state', 'They should ask that provider if it will honor a West Virginia form.')],
    done='You read the hard part and filled in a whole form. Next week: a different power of attorney, for money, and the state registry.',
    home_sheet='''<p class="g-intro">This page is for you. It is optional, and nobody collects it. Choosing no form is fine.</p>
<h2>1. Read one form</h2><p>Read it slowly, with someone you trust if you like. Circle anything you don’t understand.</p>
<h2>2. Talk with the person you might name</h2><ul class="g-tick"><li>“Would you be willing to speak for me if I couldn’t?”</li><li>“Would you follow my wishes, even if you disagreed?”</li><li>“Can doctors reach you by phone?”</li></ul>
<h2>3. Talk with your doctor</h2><p>Bring the form to your next visit. Ask what CPR, a breathing machine and tube feeding would mean for you.</p>
<h2>4. Fill in what you are sure of</h2><p>Use a pen. Leave anything you are unsure of blank for now.</p>
<h2 class="stop">Do not sign or date it yet</h2><p>You sign in front of two witnesses and a notary. We set aside time at the end of Week 6.</p>
<h2>Questions?</h2><p>WV Center for End-of-Life Care: 304-293-0695 · wvendoflife.org</p>''',
)

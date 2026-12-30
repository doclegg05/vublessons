# Money Management course: design

Status: approved by Britt on December 29, 2026. Britt asked for the whole course to be built and left remaining decisions to the builder.
Each point is marked **Britt** (Britt said it) or **Call** (proposed here; Britt can change it).

## 1. Why this course

Britt's students, mostly retired veterans in West Virginia, have asked about end-of-life planning: living wills, powers of attorney and medical powers of attorney. Britt has done this through the WV Center for End-of-Life Care and wants students to do the same, step by step. Money basics come first. (**Britt**)

There is no direction from administration yet. This is an early start, and the length was flexible until Britt settled on seven weeks. (**Britt**)

**Success:** a student leaves with a working budget, a "where everything is" document, and end-of-life forms that are signed, or complete and ready to sign. They know who has copies and how to reach the state registry.

## 2. Goals, non-goals and failures to avoid

**Goals**
- Track a month of money and build a monthly budget in Excel.
- List accounts, bills, beneficiaries and important papers in Word.
- Understand each end-of-life document, practice it together, then complete the official form privately.
- Offer signing with witnesses and a notary at the end of Week 6, with make-up signing in Week 7. (**Britt**)

**Non-goals (Call)**
- Writing a last will. Week 3 explains what it does and where to keep it, then refers students to an attorney or legal aid.
- Investing, tax preparation, or the Social Security, SBP and TSP topics already in Financial Readiness.
- POST and DNR orders. These are medical orders made with a clinician. Week 4 says so in one line.
- Lesson videos.

**This fails if**
- A student signs a living will without knowing what it refuses.
- Anyone feels pushed toward a choice, or has to share private details.
- The site saves or sends a student's personal, medical or financial information.
- A practice form is mistaken for a valid one.
- The course depends on a notary who isn't there.

## 3. Constraints

**Teaching (standing decisions from Britt)**
- Follow-the-leader labs: Britt shows a step on the projector, then everyone does it. One or two actions per slide, each with "You should see."
- No solo work except the tests. No capstone, breaks, timers or worksheet minute limits.
- Every working slide names the program and file.
- Slides never scroll. Body text is at least 24px.
- The room moves at about twice the planned pace, so each lab has extra rounds and a "Done early?" task.
- Week 7 is test day, with no lecture or new material.

**Platform:** follow the repository `AGENTS.md`: accessibility, self-hosted assets, no outside CDNs, no copyrighted screenshots without justification.

**Legal**
- This is education, not legal advice. Every end-of-life page says so and points to an attorney or legal aid.
- Slides explain what a form says. They never recommend a medical choice, a form or a particular person.
- Being a notary does not authorize drafting legal records or giving legal advice (WV Code 39-4-23).

## 4. Facts the lessons rest on

Checked December 29, 2026. Recheck every item, link, fax number and form version within two weeks before the course starts.

### Medical forms
Source: wvendoflife.org forms, revised June 2022, and WV Code 16-30-4.

- There are three choices: living will, medical power of attorney, or a combined form.
- **The living will is not a list of options.** Signing it means that if the person is terminally ill and can't speak for themselves, they refuse CPR, a ventilator, dialysis, and food and fluids by IV or tube. Comfort care, pain medicine, and food and drink by mouth continue. The combined form contains the same statement.
- A medical power of attorney alone names a decision-maker without that built-in refusal. It has space for special directives.
- A medical power of attorney takes effect only while the person can't make their own decisions. It names one representative and one successor.
- All three forms need two adult witnesses and a notary.
- A witness can't be: related by blood or marriage; entitled to part of the estate; financially responsible for the person's care; the attending physician; the representative or successor; or someone who signed for the person.
- The forms ask for date of birth and the last four digits of the Social Security number.
- A lawyer isn't required. A new form replaces the old one, and a photocopy is valid.

### State registry
- Students mark "Yes, I opt in" on the form, then fax it to 844-616-1415 or mail it to WV e-Directive Registry, 64 Medical Center Drive, PO Box 9022 Health Sciences North, Morgantown, WV 26506-9022. No online upload was found.
- Members of the WV Health Information Network can search it. Other treating providers can request a copy. **Do not say that every WV hospital can see it.** That is unconfirmed.
- Phone: 304-293-0695. Older files list 877-209-8086. Call to confirm before printing anything.

### Financial power of attorney
Source: WV Code 39B-1-104, 105, 109, 110 and 39B-3-101.

- It is a separate document and does not cover health care decisions.
- State law includes a form anyone may use. It has 14 lines of general authority, including "all preceding subjects," and 9 optional lines of specific authority, such as making gifts or changing beneficiaries.
- **It takes effect as soon as it is signed** unless the special instructions say otherwise. It continues if the person becomes incapacitated unless it says otherwise, and ends at death.
- It must be acknowledged before a notary. The section on signing doesn't require witnesses.
- Unconfirmed: whether it must be recorded with the county clerk for real estate. The lesson tells students to ask.

### Notary
Source: WV Secretary of State and WV Code 39-4.

- Applicants must be 18 or older, a US citizen or permanent resident, live or work in WV, read and write English, and have a high school diploma or equivalent. They apply online, pay $52 and swear they have read the law. The commission lasts five years. No exam, course or bond requirement was found. Processing time is unknown.
- A notary can't act on their own or their spouse's documents, or where either benefits directly.
- The signer appears in person with government ID that is current or expired no more than three years.

## 5. Approaches

**Form practice**
1. **On-screen practice form, then the official form. Chosen by Britt.** It suits the follow-along labs and keeps private details out of class. It takes the most work and must be updated if the state form changes.
2. Paper only. Simple and close to the real thing, but with less computer work.
3. The state's PDF on screen. It uses the real document, but no fillable fields were found in the files checked.

**How it is built (Call)**
1. **A separate Money Management course and lesson builder, copied from the guided Digital Literacy Level 2 format. Chosen.** The course looks familiar and Level 2 stays untouched. The cost is some duplicated code.
2. Turn the Level 2 builder into a shared one. Less duplication, but it is tied to that course's name, videos, storage and roughly 40 test files, so it puts a finished course at risk.
3. Expand Financial Readiness. That course has a different structure and purpose.

## 6. The course

Catalog title: **Money Management**. Subtitle: "Seven weeks to organize your money, your papers and your wishes." Folder: `courses/money-management/`. Progress key: `mm`. Classes are planned at about two hours, like Level 2. (**Call**)

Expected class size is 2 to 6 students. The start is January or February 2027, not yet set. (**Britt**)

One fictional retiree, **Ruth Dawson**, runs through every week. Her budget, papers and forms build into one complete example, with consistent income, bills and family throughout. (**Call**)

| Week | Class does together | Program | Student leaves with |
|---|---|---|---|
| 1. Where the money goes | Pre-test. Enter Ruth's month of income and spending, sort it into categories, total it and find what's left. | Excel | A money log and a blank copy |
| 2. A budget that works | Separate needs, wants and yearly bills. Build planned versus actual columns, handle a surprise bill, and spot a forgotten subscription. | Excel | A budget and a blank copy |
| 3. Where everything is | List accounts by institution, bills, insurance, beneficiaries, papers and contacts. Learn why a beneficiary form can override a will. | Word | A "Where everything is" document |
| 4. Medical wishes | Compare the three medical forms. Read what the living will refuses. Fill in Ruth's combined form. | Practice form | Practice printout and all three blank official forms |
| 5. Money decisions and the registry | Choose an agent safely. Fill in Ruth's financial power of attorney. Prepare the registry opt-in and fax or mail cover sheet. | Practice form, Word | Practice printout, blank form and cover sheet |
| 6. Ready for family, ready to sign | What family does in the first days, the family binder, course review and a private form check. Then optional signing. | Word | Binder checklist, and signed or ready-to-sign forms |
| 7. Test day | Post-test and final class paperwork. Make-up signing. No lecture. | Online test | Results |

**Class work and home work**
- In class, everyone works on Ruth's information only. Students complete their own budget, papers and official forms at home or privately. (**Britt** agreed to practice together first, then real forms.)
- Weeks 1 to 5 end with a one-page "Do yours at home" sheet: what to fill in, what to leave unsigned, and what to bring back. It is optional and never collected. (**Call**)
- Lab computers hold Ruth's files only. Students take blank copies home on paper or their own flash drive. No personal budgets, account lists or forms are saved on a lab computer. (**Call**)
- Someone who arrives in Week 6 with a blank or partly filled form can finish privately and sign that day, sign in Week 7, or take it home. (**Call**)

**Week 4 rules**
- Ruth's choice of the combined form is labeled "Ruth's choice, not advice."
- The refusal language is read together before anyone fills in the form. A check question confirms that everyone understands it.
- All three blank forms go home, along with "none of these, for now" as a respected choice.
- Before class, students are told the topic is coming, and that they may pass or step out at any time.
- VA patients may also ask their VA care team about VA Form 10-0137.

**Week 5 rules**
- Cover how an agent can misuse the power, and how to limit, revoke or name a backup.
- Show clearly that this form takes effect at signing by default.
- Ruth leaves the optional specific powers blank. The lesson explains why these need extra care and possibly an attorney.

## 7. The practice forms

Two pages: the combined medical form and the financial power of attorney.

- Same questions, in the same order, as the official forms. Wording comes from the WV Code. They don't copy the Center's logo or layout.
- "PRACTICE FORM. NOT VALID. DO NOT SIGN." stays visible on every screen and every printed page.
- One section at a time with large controls, so it matches the slides.
- Each page shows a fact card for Ruth with what to type. A notice says to use only Ruth's information.
- Signature, witness and notary areas are shown and explained, but can't be filled in. The Social Security boxes are pre-filled with obviously fake digits.
- Nothing is saved, sent or logged. Closing or refreshing clears it, and a "Start over" button does the same.
- Students can print the result as an example.
- The page shows the date and version of the official form it was checked against.
- Links to blank medical forms go to the Center's site. The financial form is printed from the current WV Code text. Printed copies are brought to class in case a link or the internet fails.

## 8. Signing

**Order of Week 6:** teaching and review first, then a private form check, then signing. Signing is always optional.

- **Form check:** students use a checklist to look over their own form. Staff may point out a blank line, but don't suggest an answer.
- **Setup:** a table away from the class, one student at a time. With 2 to 6 students, no sign-up slots are needed and Week 6 keeps its full content. Students who are waiting work on their family binder checklist.
- **People needed on both days:** a notary and two eligible witnesses. Plan on people other than Britt as witnesses. It is unconfirmed whether a notary may also witness.
- **Classmates as witnesses:** allowed only if they meet every rule above and are willing. Each witness reads the eligibility statement on the form.
- **Bring:** unsigned form and government ID.
- **Afterward:** students make copies for their decision-maker and doctor, and fax or mail their own registry copy. VUB keeps no copies. (**Call**)
- **No notary:** students leave with complete, unsigned forms and a "where to get this signed" checklist. Nothing else in the course changes.

**Week 7:** the post-test comes first. Make-up signing happens away from anyone still testing.

## 9. Tests

Two parallel 20-question forms with matching topics and counts. (**Call**)

| Topic | Questions |
|---|---|
| Tracking money | 3 |
| Budgeting | 3 |
| Accounts and papers | 3 |
| Medical forms | 5 |
| Financial power of attorney and registry | 4 |
| First steps for family | 2 |

- Questions test understanding and never ask about a student's own wishes or finances.
- Provide online and printable versions with answer keys.
- Reuse the Level 2 test experience and results report, with this course's own names and storage so records never mix.
- As in Level 2, submitting a test sends the student's name, answers and score to Britt. Students are told this first. The rule against sending personal information covers their finances, health and legal choices, not test results. (**Call**)
- Week 6 reviews every topic with group questions, without showing test items.

## 10. Materials

- Course home, syllabus and instructor guide.
- Weeks 1 to 6: slide deck with notes, matching step-by-step worksheet, answer guide, lesson plan and run sheet.
- Week 7: a one-page test-day run sheet and the test link. No teaching deck.
- Excel and Word starter files, plus finished examples.
- Handouts: form comparison, witness rules, "where to get this signed," registry cover sheet, family binder checklist and helpful contacts.
- Existing Financial Readiness checklists are a starting point. Copy and adapt them; don't change the originals.
- Contacts include WV Senior Legal Aid (800-229-5068) and Legal Aid of WV (866-255-4370). Confirm who qualifies and whether they help with these documents before printing.

Worksheets never ask for full account numbers, passwords or Social Security numbers.

## 11. Build order

Because the start could be as early as January, each week is finished in teaching order and is ready to use on its own. The pre-test is built with Week 1.

1. Course shell, builder, pre-test and Week 1, for Britt to review before the rest is built.
2. Weeks 2 and 3.
3. Practice forms and Weeks 4 and 5, for a second review.
4. Week 6, the post-test and Week 7.
5. Full check: links, accessibility, slide fit, test alignment and a fresh fact check.

The course appears on the live site only when Britt approves publishing it.

## 12. What Britt needs to settle outside the build

- VUB approval for the topic, for signing in class, and for Britt acting as notary.
- Ask the Secretary of State's office about teaching and notarizing the same forms, whether a notary may also witness, and processing time. Apply early.
- Two witnesses for each signing day.

No legal review is planned. None is available, and the course uses the state's standard, widely accepted forms. (**Britt**) The course uses their wording unchanged and doesn't advise students what to choose.

## 13. Left to the builder

Slide counts, exact wording, Ruth's figures and family, file names, drawings, code structure and automated tests, within the rules above.

## Update, 2026-12-30: slide design

Britt rejected the first deck look (dark, neon, "Mission Control") and approved **Homeplace** from three working samples. This replaces any earlier deck styling in this document. Lesson content did not change.

- One stylesheet, `os/homeplace.css`, and one script, `os/deck.js`. The older deck and missions files are gone.
- Each press shows one action. Pictures enlarge (Z). All slides opens a map of the lesson (O). Menu holds jump, notes, full screen, text size and course home.
- The landscape moves with progress through the lesson. It holds still when the computer asks for reduced motion.
- Digital Literacy 2 is unchanged.

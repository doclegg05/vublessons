"""Official wording. quote() stops the build if a quoted line is not in the saved source text."""
import pathlib
import re

LAW = pathlib.Path(__file__).resolve().parent / 'law'
CHECKED = 'December 29, 2026'


def _flat(t):
    return re.sub(r'[\s_]+', '', t.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"'))


SOURCES = {'medical': _flat((LAW / 'combined-form-2022.txt').read_text()), 'financial': _flat((LAW / 'wv-code-39B-3-101.txt').read_text())}


def quote(source, text):
    assert _flat(text) in SOURCES[source], f'Not in the official {source} text: {text[:90]}'
    return text


# ---- Combined Medical Power of Attorney and Living Will, WV Center for End-of-Life Care, June 2022
def m(t):
    return quote('medical', t)


OPT_IN = m('The WV e-Directive Registry makes your forms immediately available to your health care providers in emergencies. If you agree to have this form and any other submitted forms included in the WV e-Directive registry and released to treating health care providers, please mark below.')
APPOINT = m('hereby appoint as my representative to act on my behalf to give, withhold, or withdraw informed consent to health care decisions in the event that I am not able to do so myself.')
ONE_NAME = m('Insert the name, address, area code, and telephone number of the person you wish to designate as your representative. Please insert only one name.')
SUCCESSOR = m('If my representative is unable, unwilling, or disqualified to serve, then I appoint')
AUTHORITY = m('This appointment shall extend to, but not be limited to, health care decisions relating to medical treatment, surgical treatment, nursing care, medication, hospitalization, care and treatment in a nursing home or other facility, and home health care. The representative appointed by this document is specifically authorized to be granted access to my medical records and other health information and to act on my behalf to consent to, refuse, or withdraw any and all medical treatment or diagnostic procedures, or autopsy if my representative determines that I, if able to do so, would consent to, refuse, or withdraw such treatment or procedures. Such authority shall include, but not be limited to, decisions regarding the withholding or withdrawal of life-prolonging interventions, subject to the special directives and limitations as stated below:')
TERMINAL = [
    m('1. IN A TERMINAL CONDITION: If I am very sick and unable to communicate my wishes for myself and I am certified by one physician, who has personally examined me, to have a terminal condition, I direct that life-prolonging intervention that would serve solely to prolong the dying process be withheld or withdrawn.'),
    m('Thus, if a physician has determined that I am in a terminal condition, I understand that completing this form would mean that I refuse cardiopulmonary resuscitation (CPR). It also means that I refuse or request the removal of a breathing machine (ventilator), dialysis, and medically administered food and fluids, such as might be provided intravenously or by feeding tube.'),
    m('I want to be allowed to die naturally and only be given medications or other medical procedures necessary to keep me comfortable. I want to receive as much medication as is necessary to alleviate my pain. Nevertheless, oral food and fluids, such as may be provided by spoon or by straw, shall be offered as desired and can be tolerated.'),
]
OTHER = [m('2. OTHER LIVING WILL SPECIAL DIRECTIVES OR LIMITATIONS ON THIS POWER: Comments about mental health treatment, funeral arrangements, autopsy, and organ donation may be placed here. My failure to provide special directives or limitations does not mean that I want or refuse certain treatments.'),
         m('In exercising the authority under this medical power of attorney, my representative shall act consistently with my special directives or limitations as stated in this advance directive.')]
NOT_TERMINAL = m('3. NOT IN A TERMINAL CONDITION: MEDICAL POWER OF ATTORNEY SPECIAL DIRECTIVES OR LIMITATIONS ON THIS POWER: Comments about tube feedings, breathing machines, cardiopulmonary resuscitation, dialysis, mental health treatment, funeral arrangements, autopsy and organ donation may be placed here. My failure to provide special directives or limitations does not mean that I want or refuse certain treatments.')
BELIEF = m('I appoint this representative because I believe this person understands my wishes and values and will act to carry into effect the health care decisions that I would make if I were able to do so and because I also believe that this person will act in my best interest when my wishes are unknown.')
BINDING = m('It is my intent that my family, my physician, and all legal authorities be bound by the decisions that are made by the representative appointed by this document and it is my intent that these decisions should not be the subject of review by any health care provider or administrative or judicial agency. It is my intent that this document be legally binding and effective and that this document be taken as a formal statement of my desire concerning the method by which any health care decisions should be made on my behalf during any period when I am unable to make such decisions.')
INCAPACITY = m('THIS MEDICAL POWER OF ATTORNEY SHALL BECOME EFFECTIVE ONLY UPON MY INCAPACITY TO GIVE, WITHHOLD, OR WITHDRAW INFORMED CONSENT TO MY OWN MEDICAL CARE.')
WITNESS = m('I did not sign the principal’s signature above for or at the direction of the principal. I am at least 18 years of age and am not related to the principal by blood or marriage, nor entitled to any portion of the estate of the principal to the best of my knowledge under any will of principal or codicil thereto, nor directly financially responsible for principal’s medical care. I am not the principal’s attending physician or the principal’s medical power of attorney representative or successor medical power of attorney representative under a medical power of attorney.')


# ---- Statutory form power of attorney, WV Code 39B-3-101
def f(t):
    return quote('financial', t)


IMPORTANT = [
    f('This power of attorney authorizes another person (your agent) to make decisions concerning your property for you (the principal). Your agent will be able to make decisions and act with respect to your property (including your money) whether or not you are able to act for yourself. The meaning of authority over subjects listed on this form is explained in the Uniform Power of Attorney Act, §39B-1-101 et seq. of this code.'),
    f('This power of attorney does not authorize the agent to make health care decisions for you.'),
    f('You should select someone you trust to serve as your agent. Unless you specify otherwise, generally the agent’s authority will continue until you die or revoke the power of attorney or the agent resigns or is unable to act for you.'),
    f('Your agent is entitled to reasonable compensation unless you state otherwise in the special instructions. This form provides for designation of one agent. If you wish to name more than one agent you may name a coagent in the Special Instructions. Coagents are not required to act together unless you include that requirement in the Special Instructions. If your agent is unable or unwilling to act for you, your power of attorney will end unless you have named a successor agent. You may also name a second successor agent.'),
    f('This power of attorney becomes effective immediately unless you state otherwise in the Special Instructions.'),
    f('If you have questions about the power of attorney or the authority you are granting to your agent, you should seek legal advice before signing this form.'),
]
GENERAL = f('I grant my agent and any successor agent general authority to act for me with respect to the following subjects as defined in the Uniform Power of Attorney Act, §39B-1-101 et seq. of this code:')
GENERAL_HOW = f('(INITIAL each subject you want to include in the agent’s general authority. If you wish to grant general authority over all of the subjects you may initial “All Preceding Subjects” instead of initialing each subject.)')
SUBJECTS = [f(t) for t in ('Real Property', 'Tangible Personal Property', 'Stocks and Bonds', 'Commodities and Options', 'Banks and Other Financial Institutions', 'Operation of Entity or Business', 'Insurance and Annuities',
                           'Estates, Trusts, and Other Beneficial Interests', 'Claims and Litigation', 'Personal and Family Maintenance', 'Benefits from Governmental Programs or Civil or Military Service', 'Retirement Plans', 'Taxes', 'All Preceding Subjects')]
SPECIFIC = f('My agent MAY NOT do any of the following specific acts for me UNLESS I have INITIALED the specific authority listed below:')
CAUTION = f('(CAUTION: Granting any of the following will give your agent the authority to take actions that could significantly reduce your property or change how your property is distributed at your death. INITIAL ONLY the specific authority you WANT to give your agent.)')
POWERS = [f(t) for t in ('Create, amend, revoke, or terminate an inter vivos trust', 'Make a gift, subject to the limitations of the West Virginia Uniform Power of Attorney Act and any special instructions in this power of attorney', 'Create or change rights of survivorship',
                         'Create or change a beneficiary designation', 'Authorize another person to exercise the authority granted under this power of attorney', 'Waive the principal’s right to be a beneficiary of a joint and survivor annuity, including a survivor benefit under a retirement plan',
                         'Exercise fiduciary powers that the principal has authority to delegate', 'Disclaim or refuse an interest in property, including a power of appointment', 'Access the content of electronic communications')]
LIMIT = f('An agent that is not my ancestor, spouse, or descendant MAY NOT use my property to benefit the agent or a person to whom the agent owes an obligation of support unless I have included that authority in the Special Instructions.')
EFFECTIVE = f('This power of attorney is effective immediately unless I have stated otherwise in the special instructions.')
NOMINATE = f('If it becomes necessary for a court to appoint a [conservator or guardian] of my estate or [guardian] of my person, I nominate the following person(s) for appointment:')
RELIANCE = f('Any person, including my agent, may rely upon the validity of this power of attorney or a copy of it unless that person knows it has terminated or is invalid. Unless expressly stated otherwise, this power of attorney is durable and shall remain valid if I become incapacitated.')
DUTIES_INTRO = f('When you accept the authority granted under this power of attorney, a special legal relationship is created between you and the principal. This relationship imposes upon you legal duties that continue until you resign or the power of attorney is terminated or revoked. You must:')
DUTIES = [f(t) for t in ('(1) Do what you know the principal reasonably expects you to do with the principal’s property or, if you do not know the principal’s expectations, act in the principal’s best interest; act in good faith;', '(2) Do nothing beyond the authority granted in this power of attorney; and',
                         '(3) Disclose your identity as an agent whenever you act for the principal by writing or printing the name of the principal and signing your own name as “agent” in the following manner:')]
AGENT_SIGNS = f('____________________________by______________________________ (Principal’s Name) (Your Signature) as Agent')
DUTIES_MORE_INTRO = f('Unless the special instructions in this power of attorney state otherwise, you must also:')
DUTIES_MORE = [f(t) for t in ('(1) Act loyally for the principal’s benefit;', '(2) Avoid conflicts that would impair your ability to act in the principal’s best interest;', '(3) Act with care, competence, and diligence;', '(4) Keep a record of all receipts, disbursements, and transactions made on behalf of the principal;',
                              '(5) Cooperate with any person that has authority to make health care decisions for the principal to do what you know the principal reasonably expects or, if you do not know the principal’s expectations, to act in the principal’s best interest; and attempt to preserve the principal’s estate plan if you know the plan and preserving the plan is consistent with the principal’s best interest.')]
ENDS_INTRO = f('You must stop acting on behalf of the principal if you learn of any event that terminates this power of attorney or your authority under this power of attorney. Events that terminate a power of attorney or your authority to act under a power of attorney include:')
ENDS = [f(t) for t in ('(1) Death of the principal;', '(2) The principal’s revocation of the power of attorney or your authority;', '(3) The occurrence of a termination event stated in the power of attorney;', '(4) The purpose of the power of attorney is fully accomplished; or',
                       '(5) If you are married to the principal, a legal action is filed with a court to end your marriage or for your legal separation, unless the Special Instructions in this power of attorney state that such an action will not terminate your authority.')]
LIABILITY = [f('The meaning of the authority granted to you is defined in the Uniform Power of Attorney Act, §39B-1-101 et seq. of this code. If you violate the Uniform Power of Attorney Act, as set forth in §39B-1-101 et seq. of this code, or act outside the authority granted, you may be liable for any damages caused by your violation.'),
             f('If there is anything about this document or your duties that you do not understand, you should seek legal advice.')]

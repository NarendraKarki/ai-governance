# Human oversight in practice

Part 8 of the AI Governance Series. Educational material, not legal or clinical advice.

## What this is

A human in the loop is not oversight unless that person can catch the AI's mistakes and stop it. Most organisations can show that a person approves every AI output. Few can show that the person would notice when the AI is wrong. This workbook turns oversight into something you can test and measure.

## A person in the loop is not the same as oversight

| | A person in the loop | Oversight |
|---|---|---|
| What it means | Someone approves every output | Someone can judge the output and is able to say no |
| How it is measured | Was it signed? | Time per decision, override rate, seeded errors caught, time to stop |
| The easy option | Approving is the fastest option | Disagreeing is as easy as agreeing |
| The screen | Shows the answer | Shows how sure the AI is and why |
| Switching it off | Only the vendor can | The person on shift can, and work continues safely without it |

This folder holds one workbook, `AI_Human_Oversight.xlsx`:

| Sheet | What it does |
|---|---|
| Read Me | The idea, the worked example, how to use it, seeded-test ground rules, legal basis |
| Oversight Design | Eleven checks: the five oversight capabilities, competence and training, authority, support, monitoring, and two UK checks; who owns each, how to test it, the worked finding |
| Measures | Five measures with the organisation's own thresholds, calculated from the logs |
| Review Log | The worked example's test week, shift by shift |
| Seeded Tests | Twenty planted cases with a known correct answer, what the reviewer did and how long it took |
| Stop Drill | Who can stop the AI, how, and how long it took, step by step |
| Actions | The design changes the findings lead to, with owners, dates and a re-test |
| Templates | Oversight Design, Review Log, Seeded Tests, Stop Drill and Measures, blank; the blank Measures sheet calculates from the other templates |

## The worked example

Wrenfield Hospitals (fictional) runs emergency departments in England and Ireland and uses one vendor's AI tool to set triage priority. A triage clinician approves every priority before it counts.

Over a test week the review log shows about 400 cases a shift, about 4 seconds per review and about 1 override in 300. The hospital then plants 20 cases where the AI's priority is deliberately wrong. Reviewers catch 3; every catch took 20 seconds or more, every miss 5 seconds or less. Approving takes one key; overriding takes three screens and a mandatory note. The screen shows the priority but not how sure the AI is. A stop drill takes 47 minutes, because only the vendor can switch the tool off.

Nobody was careless: the design made agreeing the fastest option. The actions change the design (workload, a confidence display, a one-step override, a stop control the nurse in charge can use) and re-test it. The hospital, its vendor, staff and all figures are fictional.

## Legal basis for the worked example (EU and UK)

EU AI Act, consolidated text of 27 July 2026 (CELEX 02024R1689-20260727, [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02024R1689-20260727)), read 14 October 2026:

- Emergency healthcare patient triage systems are high-risk (Annex III point 5(d)). A tool that is also a medical device needing a notified body is high-risk through Art 6(1) and Annex I as well; Regulation (EU) 2017/745 remains in Annex I Section A.
- High-risk systems must be designed so natural persons can effectively oversee them (Art 14(1)). Overseers must be enabled, as appropriate and proportionate, to understand the system's capacities and limitations and monitor it; remain aware of automation bias; interpret the output correctly; disregard, override or reverse it; and interrupt it through a stop button or similar procedure that halts it in a safe state (Art 14(4)(a)-(e)).
- Deployers assign oversight to people with the necessary competence, training and authority, and the necessary support (Art 26(2)), and monitor operation (Art 26(5)).
- The high-risk duties apply from 2 December 2027 (Annex III route) or 2 August 2028 (Annex I route) (Art 113(c)). Which date binds a system on both routes is not settled by the text. Deferred, not removed.

EU medical devices, Regulation (EU) 2017/745, consolidated text of 19 July 2026 ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2017/745/2026-07-19/eng)), read 14 October 2026:

- Software intended to provide information used to take decisions with diagnosis or therapeutic purposes is class IIa; class IIb where a decision may cause a serious deterioration of health or a surgical intervention; class III where it may cause death or an irreversible deterioration (Annex VIII, Rule 11). Whether a given triage tool is a medical device, and its class, depends on its intended purpose; this workbook does not assign one. The Commission's proposal to rewrite Rule 11 (COM(2025) 1023) is not law.

UK GDPR ([legislation.gov.uk](https://www.legislation.gov.uk/eur/2016/679/chapter/III/section/4A), revised text, read 14 October 2026):

- A decision is based solely on automated processing where there is no meaningful human involvement in taking it; a significant decision has a legal or similarly significant effect (Art 22A).
- Significant decisions based on special category data, such as health data, may not be solely automated unless explicit consent, or necessity for a contract or authorisation by law together with Art 9(2)(g), applies (Art 22B). Safeguards include information, representations, human intervention and the right to contest (Art 22C).
- A 4-second review with 1 override in 300 may not be meaningful involvement; whether a triage priority is a significant decision is fact-specific.

NHS clinical safety: DCB0160 (deployment and use of health IT) is an active NHS information standard, under national review and not replaced. Persons to whom an information standard applies must comply with it unless waived (Health and Social Care Act 2012 s250(6A), [legislation.gov.uk](https://www.legislation.gov.uk/ukpga/2012/7/section/250), in force 7 July 2025). This workbook does not reproduce DCB0160's requirements.

Not covered: the EU GDPR (not re-read; the Irish hospital's data protection position is not assessed); Irish national law; the UK Medical Devices Regulations 2002 classification of the tool; professional regulators' rules; the AI Act's provider duties beyond Art 14. The AI literacy duty (Art 4, as amended in 2026: take measures to support staff AI literacy) is relevant to training but not tested here.

## How to use it

1. List each AI system where a person reviews or approves the output; start with those affecting people's health, money or rights.
2. Fill in Oversight Design Template: test each check, do not assume it.
3. Export a week of review data into Review Log Template.
4. Plant seeded cases with a known correct answer, with clinical or business sign-off, and record them in Seeded Tests Template. Seeded cases never reach a real patient or customer, and results are reported by team and shift, not by name.
5. Run a stop drill and time it.
6. Set your own thresholds in Measures Template (yellow cells) and read the results.
7. Change the design, not just the training, and re-test.

Related parts: the risk register (Part 4) records the oversight risk; the vendor assessment (Part 6) is where a stop control and a confidence display are agreed before signing; incident response (Part 7) covers what happens when the AI is not stopped in time.

---

Educational, not legal or clinical advice. Have your legal counsel, DPO and clinical safety officer review any decision before it is relied on. Licensed under CC BY 4.0.

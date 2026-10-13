# Incident response

Part 7 of the AI Governance Series. Educational material, not legal advice.

## What this is

Many AI incidents have no attacker and no breach: the AI says or does something wrong. The usual triggers do not fire, and the usual steps do not work. This workbook helps a firm recognise AI incidents, decide quickly which reporting clocks have started (and record why others have not), run the incident from a log, and learn from it.

## Normal incident response is not enough

| | Normal incident response | AI incident response |
|---|---|---|
| The trigger | An alert, malware, a break-in, a breach | Often none: the AI followed instructions hidden in content, or a model update changed its behaviour |
| Who notices | Security monitoring | Finance, complaints, operations or customers |
| Reproduce it | Replay the attack | The same input can give a different output; show the cause from stored prompts, outputs and tool calls |
| Roll back | Restore the system | The model belongs to the provider; you need a version pin or a way to switch the AI or its tools off |
| Evidence | System and access logs | Also prompts, outputs, retrieved sources, tool calls and model version, kept long enough to investigate |
| The question | Was data breached? | Also: what did the AI do, to whom, and can you show it? |

The split between standard and AI-specific incident types in the workbook is a judgement, not a legal category.

## One incident, several clocks, or none

One incident can start several reporting clocks at once, each with its own trigger, recipient and deadline. Often the AI-specific law starts none of them, and the firm still has to act. The Clocks sheet asks nine questions in plain terms, with a general reason, the UK and EU basis as a verified worked example, and an empty column for your own jurisdiction's law.

This folder holds one workbook, `AI_Incident_Response.xlsx`:

| Sheet | What it does |
|---|---|
| Read Me | Normal vs AI incident response, the clocks, the worked example, how to use it, sources |
| Incident Types | Ten incident types, each marked standard or AI-specific, with how it shows up, first containment and evidence to keep |
| Severity | Four levels, set on harm and control rather than on whether there was an attacker |
| Clocks | The worked example: nine questions, who reports to whom, general reason, UK and EU basis, your jurisdiction, deadline, decision and reason |
| Log | The worked example's hour-by-hour log, with a live clock tracker (deadline and Met, Open or Missed) |
| Review | The worked example's post-incident review |
| Clocks Template, Log Template, Review Template | The same sheets, blank |

## The worked example

Kestrel Lane Energy (fictional), an electricity supplier in Great Britain with more than 250,000 customers, and its EU subsidiary, which also supplies electricity and is large enough to be in scope of NIS2 through its Member State's law, run one customer-service AI agent that can answer questions, issue refunds and change account details.

Incident 1: an email with hidden instructions makes the agent disclose another customer's details and approve three refunds, one of them on a subsidiary customer's account. Finance notices first, not security. The cause is shown from stored logs, because replaying the email gives a different reply. Clocks: a breach report to the Information Commission (initial report the same afternoon, details to follow); a precautionary NIS2 early warning from the EU subsidiary within 24 hours, then its incident notification within 72 hours, with the final report still open; not a UK NIS incident, because electricity supply was not affected; no EU AI Act clock, because this agent is not high-risk.

Incident 2: an unannounced model update makes the agent tell customers in payment difficulty to pay in full. No breach, no attacker, and no reporting clock under the laws checked here (sector rules are flagged for confirmation). The firm acts anyway: the affected customers are put right, and the missed change notice is raised under the vendor contract.

Dates are set in November 2026, after the Information Commission replaced the Information Commissioner. The firm, its vendor and the incidents are fictional.

## Legal basis for the worked example (UK and EU)

UK GDPR ([legislation.gov.uk](https://www.legislation.gov.uk/eur/2016/679/contents), latest revised version, read 8 October 2026):

- A personal data breach is a breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data (Art 4(12)).
- The controller notifies the regulator without undue delay and, where feasible, not later than 72 hours after becoming aware, unless the breach is unlikely to result in a risk to people (Art 33(1)); information may follow in phases (Art 33(4)); every breach is recorded (Art 33(5)). A processor tells the controller without undue delay (Art 33(2)).
- The Information Commission replaced the Information Commissioner on 30 September 2026 (Data (Use and Access) Act 2025).

UK NIS Regulations 2018 ([legislation.gov.uk](https://www.legislation.gov.uk/uksi/2018/506/contents), revised text, read 9 October 2026):

- A GB electricity supplier to more than 250,000 final customers is an operator of essential services (Schedule 2, para 1(2)(a)(i)).
- An operator must notify incidents with a significant impact on the continuity of the essential service, judged by users affected, duration and geographical area, without undue delay and no later than 72 hours after becoming aware (reg 11).
- The Cyber Security and Resilience (Network and Information Systems) Bill was in the Lords' final stages in October 2026 and is not law; it is not applied here.

NIS2, Directive (EU) 2022/2555 ([EUR-Lex](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng), read 8 October 2026):

- Electricity undertakings carrying out the function of supply are covered (Annex I); size rules apply. Entities notify significant incidents to their CSIRT or competent authority: early warning within 24 hours, incident notification within 72 hours, final report within one month (Art 23). NIS2 applies through each Member State's national law.

EU AI Act (consolidated text of 27 July 2026, CELEX 02024R1689-20260727, [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02024R1689-20260727), read 8 October 2026):

- Providers of high-risk AI systems report serious incidents: within 15 days of awareness, 2 days for a widespread infringement or a serious and irreversible disruption of critical infrastructure, 10 days for a death (Art 73). Deployers of high-risk systems inform the provider immediately (Art 26(5)) and keep logs for at least six months (Art 26(6)).
- Annex III point 2 covers only safety components in the management and operation of electricity supply, so this customer-service agent is not high-risk. Classification of Annex III systems and deployer duties apply from 2 December 2027 (Art 113(c)).
- Providers of general-purpose AI models with systemic risk report serious incidents to the AI Office without undue delay (Art 55(1)(c)): the model provider's clock, not the deployer's.

Not covered: the EU GDPR Art 33 wording (not re-read for this workbook; the proposal to move to 96 hours is not law); national NIS2 laws; sector, consumer and insurance notice rules.

## How to use it

1. Before an incident: fill the "your jurisdiction" column of Clocks Template with your own law; agree who can switch the AI off and how fast; make sure the vendor contract keeps the logs you will need.
2. When it happens: classify the incident (Incident Types) and set severity (Severity). Enter the awareness time on Log Template; the clock tracker calculates each deadline.
3. Within hours: answer each question on Clocks Template and record why. A No needs a reason as much as a Yes.
4. After: complete Review Template. Re-test the fix on every model change.

Related parts: the AI risk register (Part 4) tracks the risks an incident reveals; the vendor assessment (Part 6) is where log retention, change notice and incident clauses are agreed before signing.

---

Educational, not legal advice. Have your DPO or legal counsel review any incident decision before it is relied on. Licensed under CC BY 4.0.

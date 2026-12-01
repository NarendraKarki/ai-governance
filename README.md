# AI Governance Series - practical artifacts, verified against primary law

## What is AI governance?

AI governance is how an organisation directs and controls its use of
artificial intelligence: who may use which AI tools, on what data, under whose
oversight, with what checks before an output is relied on or a system goes
live - and who is accountable when it goes wrong. It covers everything from an
employee pasting text into a chatbot to an autonomous agent acting on the
organisation's behalf.

## Why it matters

Two forces make this urgent. First, AI has moved into decisions that affect
people - hiring, credit, eligibility, access to services - and into everyday
workflows that touch personal and confidential data. Ungoverned, that produces
concrete harm: regulatory fines, biased outcomes, data privacy leaks,
reputational damage, security vulnerabilities, intellectual property loss,
shadow AI growth, financial waste, lack of accountability, and loss of
customer trust.

Second, the law has caught up. Jurisdictions now attach real obligations to
automated processing - lawful grounds, impact assessments, transparency,
human oversight, transfer restrictions, breach deadlines - and those
obligations differ by country and stack rather than substitute. Some carry
criminal penalties. A firm processing data from more than one country has to
satisfy them all at once, which is why a generic "global AI policy" fails and
jurisdiction-specific governance is the working answer.

## The series

This repository is a series. Each part becomes a working, verified artifact
here as it is published - policies people can follow, obligations checked
against the consolidated primary legislation, and research notes that show
the working.

| # | In this series | Status |
|---|---|---|
| 1 | **AI acceptable use policies** | **Live** - thirteen jurisdictions: UK, Bahrain, EU, India, Singapore, UAE, Oman, US, China, Australia, Canada, and Japan published and verified within their stated scopes; Saudi Arabia published, government data scope ([below](#1-ai-acceptable-use-policies)) |
| 2 | **Classifying AI systems by risk** | **Live** - the EU AI Act as consolidated after the Digital Omnibus ([below](#2-classifying-ai-systems-by-risk)) |
| 3 | **Bias and fairness testing** | **Live** - three fairness criteria that cannot all hold at once, tested on a synthetic bank's credit model ([below](#3-bias-and-fairness-testing)) |
| 4 | **AI risk registers and model inventories** | **Live** - two records instead of one spreadsheet, tested on a synthetic retail group with six AI systems ([below](#4-ai-risk-registers-and-model-inventories)) |
| 5 | **Impact assessments** | **Live**: the DPIA the law already asks for, and the FRIA only some firms owe, told apart on a fictional insurer's underwriting model ([below](#5-impact-assessments)) |
| 6 | **Vendor assessment** | **Live**: what normal due diligence misses inside an AI tool you buy, layer by layer, and the contract clause each gap needs, on a fictional law firm's contract-review tool ([below](#6-vendor-assessment)) |
| 7 | **Incident response** | **Live**: AI incidents with no attacker and no breach, which reporting clocks start (or none), an hour-by-hour log with a live clock tracker, on a fictional energy supplier's customer-service agent ([below](#7-incident-response)) |
| 8 | **Human oversight in practice** | **Live**: a human in the loop is not oversight unless they can catch the AI's mistakes and stop it; design checks, measures, seeded tests and a stop drill, on a fictional hospital's emergency triage tool ([below](#8-human-oversight-in-practice)) |

**Related work.** [Post-quantum cryptography migration checklist for financial institutions](pqc-migration/README.md): 86 controls, a regulatory map and a sign-off test for confirming migration is complete.

**Educational, not legal advice.** Every artifact is a template for learning
and adaptation. Have your data protection lead or qualified legal counsel
review anything before adoption.

## What makes this different

- **Jurisdiction depth.** Most AI governance material stops at the EU and US.
  This project builds verified, jurisdiction-specific artifacts - including the
  GCC (Bahrain, Saudi Arabia, UAE, Oman), where verified, primary-source
  coverage is hardest to find.
- **Primary sources only.** Obligations are verified against the consolidated
  legislation texts, not summaries or blog posts. Each artifact ships with a
  research note recording every obligation, its source, and the verification
  date. Where a jurisdiction's authoritative text is not English (Bahrain's is
  Arabic), that is treated as a finding, not a footnote.
- **Usable rules.** Obligations are written as rules a team can follow. Article
  numbers live in the research notes, not the policy text.

## 1. AI acceptable use policies

The first artifact of the series: complete, per-jurisdiction policy sets, each
built on the same skeleton so they can be read side by side. Thirteen
jurisdictions are live: the UK,
Bahrain, the EU, India, Singapore, Saudi Arabia, the UAE, Oman, the United
States, China, Australia, Canada, and Japan.

Each policy scales its controls through **levels of use**. The levels are the
organisation's own classification, not categories defined in any law - but
every level boundary is placed where a statutory duty actually begins, so
classifying a use also identifies the legal obligations that attach to it.
Each folder README states how its levels map to that jurisdiction's law.

### United Kingdom - published

**[policies/uk/](policies/uk/)** - full policy, one-page staff guide,
enterprise governance annex, and research note. Word versions in
[downloads](policies/uk/downloads/).

Built on the UK data protection regime as it stands after the Data (Use and
Access) Act 2025:

- [UK GDPR](https://www.legislation.gov.uk/eur/2016/679/contents) and the
  [Data Protection Act 2018](https://www.legislation.gov.uk/ukpga/2018/12/contents),
  as amended - lawful basis, data minimisation, impact assessments,
  automated decision-making safeguards, breach notification, transfers
- [Data (Use and Access) Act 2025](https://www.legislation.gov.uk/ukpga/2025/18/contents/data.html) -
  the reframed automated-decision rules, the new complaints-handling duty,
  and the reworded international transfer test
- [Equality Act 2010](https://www.legislation.gov.uk/ukpga/2010/15/contents) -
  non-discrimination in AI-informed decisions
- [Copyright, Designs and Patents Act 1988](https://www.legislation.gov.uk/ukpga/1988/48/contents) -
  intellectual property in AI inputs and outputs
- [ICO guidance on AI and data protection](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/artificial-intelligence/guidance-on-ai-and-data-protection/)

### Kingdom of Bahrain - published

**[policies/bahrain/](policies/bahrain/)** - full policy, one-page staff
guide, enterprise governance annex, research note, and source register. Word
versions in [downloads](policies/bahrain/downloads/). Every cited obligation
verified against the enacted Arabic; the verification record - gates stated,
then closed in public - is in the [folder README](policies/bahrain/README.md).

Built on Bahrain's personal data protection regime - a system with features
that reshape AI governance: prior notice to the regulator before automated
processing, prior written authorisation for defined categories (where silence
past the statutory period is a refusal), and criminal penalties attached to
several duties:

- Personal Data Protection Law - Law No. (30) of 2018
  ([Personal Data Protection Authority](https://www.pdp.gov.bh/en/regulations.html))
- The implementing Ministerial Orders Nos. 42-51 of 2022
  ([executive decisions](https://www.pdp.gov.bh/en/executive-decisions.html)) -
  transfers outside the Kingdom and the adequate-countries record, technical
  and organisational measures, notifications and prior authorisation,
  sensitive personal data, Data Protection Guardians, data subject rights,
  complaints
- Read against the enacted Arabic in the
  [Official Gazette](https://www.legalaffairs.gov.bh/OG/3593.pdf) where held -
  Bahraini law is enacted in Arabic, and comparing the enacted text with the
  official English translations surfaced substantive divergences, recorded in
  the research note

### European Union - published

**[policies/eu/](policies/eu/)** - full policy, enterprise governance annex,
research note, and source register. Word versions in
[downloads](policies/eu/downloads/). Annex III read item by item against the
consolidated text; the verification record is in the
[folder README](policies/eu/README.md).

Built on Union law as it stands after the Digital Omnibus - a framework where
some AI practices are prohibited outright and the rest commences in stages:

- [AI Act - Regulation (EU) 2024/1689, consolidated 27 July 2026](https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng) -
  prohibited practices, the staged commencement schedule, and the transparency
  obligations in force since August 2026
- [Digital Omnibus - Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng) -
  the amending instrument that deferred the high-risk regime to December 2027
  and August 2028 (a deferral, not an exemption - the set includes a readiness
  register so the time is used, not wasted)
- [GDPR - Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) -
  lawful basis, automated decisions, impact assessments, breach notification,
  transfers

### India - published

**[policies/india/](policies/india/)** - full policy, enterprise governance annex,
research note, and source register. Word versions in
[downloads](policies/india/downloads/). Verified against the Act, its commencement
notification and the rules; the verification record, including one correction
made when the Act was obtained, is in the
[folder README](policies/india/README.md).

Built on a framework that is enacted but largely not yet in force - the operating
obligations, the individual rights and the penalties all commence on 13 May 2027:

- [Digital Personal Data Protection Act, 2023 - No. 22 of 2023](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf) -
  grounds for processing, consent, the legitimate uses, the accuracy duty for
  decisions, children's data, Significant Data Fiduciaries, rights, and the
  penalty Schedule
- [Commencement notification - G.S.R. 843(E), 13 November 2025](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) -
  the Act's three tranches; read with the rules' own commencement in rule 1,
  since citing one without the other gives the wrong answer
- [Digital Personal Data Protection Rules, 2025 - G.S.R. 846(E)](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) -
  notice, security safeguards, breach intimation on two clocks, the one-year
  retention floor, rights machinery, and the ninety-day grievance period

### Kingdom of Saudi Arabia - published, government data scope

**[policies/saudi/](policies/saudi/)** - full policy, enterprise governance annex,
research note, and source register. Word versions in
[downloads](policies/saudi/downloads/). Every citation verified against the three
NDMO instruments held; the Implementing Regulation of the Personal Data
Protection Law, read in full on 2 September 2026, corroborates the set and
contradicts nothing in it. Scope and the remaining gates are in the
[folder README](policies/saudi/README.md).

**This set governs government data only** - public entities and business partners
handling government data. The PDPL itself and the Transfer Regulation are not yet
held; this set cannot serve a private organisation processing its own customers or
employees, and says so at section 1.1. The private-sector extension is the recorded
next step, with the Implementing Regulation's AI hooks - impact assessment on
dataset-linking, new technologies and automated decisions; explicit consent for
solely-automated decisions - already mapped in the research note. Three NDMO
instruments underpin the set:

- [National Data Management and Personal Data Protection Standards - v1.5 (2021)](https://ndmo.gov.sa) -
  personal data protection domain, classification controls, and the data management
  organisation roles
- [Data Classification Policy - v1 (2020)](https://ndmo.gov.sa) -
  the four classification levels and the principle that the highest level governs a
  combined dataset
- [Data Sharing Policy - v2.0 (2024)](https://ndmo.gov.sa) -
  the eight principles and the agreement contents that govern sharing government data
  with any external party, including AI vendors

### United Arab Emirates - published, DIFC scope

**[policies/uae/](policies/uae/)** - full policy, enterprise governance annex,
research note, and source register. Word versions in
[downloads](policies/uae/downloads/). Written for a DIFC-registered entity,
with the ADGM and federal breach positions stated - and nothing else asserted
about those regimes. Evidence tiers and open gates are in the
[folder README](policies/uae/README.md).

Three things make this edition unlike any other in the series. The UAE is
**three data protection jurisdictions, not one** - DIFC, ADGM and the federal
regime, with three different answers to the same breach question, and the free
zones an exclusion from the federal law rather than a variation on it. The
DIFC has the series' only **genuinely AI-specific instrument** - a
certification regime for autonomous and semi-autonomous systems processing
personal data, where high-risk use is gated on certification rather than
documented after the fact. And the regime's boundary is **autonomy, not
automation** - a tool becomes a regulated System the moment a vendor adds
tool-use, retrieval, memory or planning. Built on:

- DIFC Regulation 10 Accreditation and Certification Framework for Autonomous
  and Semi-Autonomous Systems Processing Personal Data
  ([DIFC Commissioner of Data Protection](https://www.difc.com/business/registrars-and-commissioners/commissioner-of-data-protection)) -
  read in full; the certification gate, the System definition, self-defined
  purposes, the Automated Systems Officer, bias and data quality evidence
- The three regimes' breach positions, verified against the official texts -
  including the finding that the widely repeated federal "72 hours" is a
  misattribution: the federal Executive Regulations that would set a period
  have not been issued, and the real 72-hour duty sits in ADGM

### Sultanate of Oman - published

**[policies/oman/](policies/oman/)** - full policy, enterprise governance
annex, research note, and source register. Word versions in
[downloads](policies/oman/downloads/). Written from the enacted Arabic texts
and checked against MTCIT's official English renderings - the Arabic governs,
and the divergences found between the two are recorded in the
[folder README](policies/oman/README.md) and source register.

Oman is one of the few jurisdictions anywhere with a **national AI policy that
binds by its own terms**: it states controls that using and developing
organisations commit to, it reaches the private sector, and it is enforced
through each institution's own sector regulator. Two findings shape the rest of
the edition. There are **two 72-hour breach clocks with different triggers** -
one to the regulator, one to the individual - and a breach can cross one
threshold and not the other. And **cross-border transfer carries the
framework's dominant penalty**: OMR 100,000 to 500,000, against a maximum of
OMR 20,000 for anything else in the law, which makes processing location a
gating question for every AI tool. Built on:

- [Personal Data Protection Law - Royal Decree 6/2022](https://mjla.gov.om/eng/legislation/decrees/details.aspx?Id=1397&type=L) -
  explicit consent as the default, the sensitive-category permit, data subject
  rights, breach notification, cross-border transfer, and the penalty structure
- Executive Regulations - Ministerial Decision 34/2024
  ([MTCIT personal data protection](https://mtcit.gov.om/sectors/governance/personal)) -
  the permit machinery and timetable, the two breach clocks, the transfer
  assessment, the Personal Data Protection Officer, and the complaints process
- The national policy for the safe and ethical use of AI systems (MTCIT,
  April 2025) - ten controls for using AI systems, thirteen for developing
  them, and the ethical principles, including a data-source traceability
  requirement that must be designed in

### Singapore - published

**[policies/singapore/](policies/singapore/)** - full policy, enterprise
governance annex, research note, and source register. Word versions in
[downloads](policies/singapore/downloads/). Every citation verified by direct
reading of the enacted Act; open gates - the subordinate legislation and the
regulator's AI guidelines - are stated in the
[folder README](policies/singapore/README.md).

Singapore's law is technology-neutral: no AI statute, no prohibited-practice
list, no right against automated decisions - and the set says so instead of
importing obligations from elsewhere. What it does have reshapes an
acceptable use policy from an unusual angle: **unauthorised disclosure or use
of personal data is a personal criminal offence turning on what the
organisation authorised**, which makes the policy itself the boundary of an
individual's criminal exposure; AI-inferred data about a person is
**accessible but not correctable** under the statute (a house standard closes
the gap); and the breach clock runs **from the notifiability assessment, not
from discovery**. Built on:

- [Personal Data Protection Act 2012](https://sso.agc.gov.sg/Act/PDPA2012) -
  2020 Revised Edition as amended, current to Act 19 of 2025: consent and its
  alternatives, purpose limitation, accuracy, protection, retention,
  transfers, access and correction, breach notification, the data
  intermediary regime, offences and enforcement

### United States - published, scoped

**[policies/us/](policies/us/)** - full policy, enterprise governance annex,
research note, and source register. Word versions in
[downloads](policies/us/downloads/). Scoped honestly: the federal sectoral
baseline plus California and Colorado, with every other state named as not
held - because there is no single US AI or privacy statute, and a set claiming
otherwise would be wrong the way a single global policy is wrong, one level
down. Open gates are in the [folder README](policies/us/README.md).

Three findings shape this edition. Colorado's AI Act duties are **in force
now** - the special-session amendment moved every operative date to 30 June
2026, so citing the 2024 act alone gives the wrong commencement. **Two
different AI tests cover overlapping ground** - Colorado catches systems that
are a substantial factor in a consequential decision, California's ADMT
regulations catch technology that substantially replaces human decisionmaking,
and the same tool can be inside one and outside the other. And in Colorado, a
**governance framework has legal effect**: the statute names the NIST AI RMF
and ISO/IEC 42001, with compliance supporting a rebuttable presumption of
reasonable care and an affirmative defense. Built on:

- Colorado SB 24-205 as amended by SB 25B-004
  ([leg.colorado.gov](https://leg.colorado.gov/bills/sb24-205)) - the high-risk
  AI regime: developer and deployer duties, impact assessments, consumer
  notices, adverse-decision rights, the ninety-day discrimination notice
- [CCPA as amended](https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?division=3.&part=4.&lawCode=CIV&title=1.81.5)
  and the [CPPA's approved regulations](https://cppa.ca.gov/regulations/) -
  automated decisionmaking technology, risk assessments submitted to the
  regulator, cybersecurity audits
- The federal sectoral baseline - FTC Act s.5, FCRA adverse action, COPPA,
  GLBA Safeguards, HIPAA ([govinfo.gov](https://www.govinfo.gov),
  [ecfr.gov](https://www.ecfr.gov)) - and the
  [NIST AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf),
  which Colorado's statute names in its own text

### People's Republic of China - published

**[policies/china/](policies/china/)** - full policy, enterprise governance
annex, research note, and source register. Word versions in
[downloads](policies/china/downloads/). PRC law is enacted in Chinese with no
official English translation, so every citation was verified against the
Chinese texts directly; the verification record is in the
[folder README](policies/china/README.md).

China regulates AI by regulating service types - recommendation algorithms,
deep synthesis, generative AI, content labelling, and, since July 2026,
anthropomorphic interaction services - all resting on three pillar laws and
the 2025 data regulations. Two findings shape this edition. The **2025
amendment to the Cybersecurity Law renumbered the law** and added an AI
article, so eight years of familiar citations now point at the wrong
provisions. And the generative AI measures reach **services offered to the
public in China while excluding internal enterprise use** - one feature
toggle can convert an internal tool into a regulated public service, so the
policy makes that line a recorded determination for every tool. Built on:

- The three pillar laws - the
  [Cybersecurity Law as amended 2025](https://flk.npc.gov.cn/), the
  [Data Security Law](https://flk.npc.gov.cn/), and the
  [Personal Information Protection Law](https://flk.npc.gov.cn/) - from the
  National Database of Laws and Regulations
- The [Network Data Security Management Regulations](https://flk.npc.gov.cn/),
  in force January 2025 - the operational layer across all three laws
- The six CAC AI instruments -
  [algorithm recommendation](https://www.cac.gov.cn/2022-01/04/c_1642894606364259.htm),
  [deep synthesis](https://www.cac.gov.cn/2022-12/11/c_1672221949354811.htm),
  [generative AI](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm),
  [content labelling](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm),
  [cross-border data flows](https://www.cac.gov.cn/2024-03/22/c_1712776611775634.htm),
  and the
  [anthropomorphic interaction measures](https://www.cac.gov.cn/2026-04/10/c_1777558395078289.htm) -
  the last in force 15 July 2026, the newest AI instrument in this series

### Australia - published

**[policies/australia/](policies/australia/)** - full policy, enterprise
governance annex, research note, and source register. Word versions in
[downloads](policies/australia/downloads/). Open gates are in the
[folder README](policies/australia/README.md).

Australia has no AI Act and, since the National AI Plan of December 2025, has
said it will regulate AI through existing law; the six practices in the
National AI Centre's Guidance for AI Adoption are guidance, and the set adopts
them as labelled house standards. Three findings shape this edition. The
Privacy Act reaches AI without naming it, because personal information is
information about a person **whether true or not** - a hallucination about a
customer is personal information, entering it is a use or disclosure, and
generating it is a collection. The **automated-decision transparency duty
commences 10 December 2026 and the compiled Act does not show it** - the
provisions are uncommenced and live only in the amending Act and the endnotes,
and they attach to decisions made after that date whatever the age of the
system or the data. And the duty is disclosure only, so the set supplies
explanation, human review and notification as house standards. Built on:

- [Privacy Act 1988 (Cth)](https://www.legislation.gov.au/C2004A03712/latest/text) -
  compilation No. 104 of 4 June 2026: the thirteen Australian Privacy
  Principles, the notifiable data breaches scheme, the penalty tiers, and the
  statutory tort for serious invasions of privacy in force since 10 June 2025
- [Privacy and Other Legislation Amendment Act 2024](https://www.legislation.gov.au/C2024A00128/asmade) -
  the automated-decision provisions and their application rule, the security
  amendment, and the commencement table
- The Information Commissioner's guidance on
  [using commercially available AI products](https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-the-use-of-commercially-available-ai-products)
  and on
  [developing and training generative AI](https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-developing-and-training-generative-ai-models),
  and the May 2026 issues paper on automated-decision transparency
- The [National AI Plan](https://www.industry.gov.au/sites/default/files/2025-12/national-ai-plan.pdf)
  and the [Guidance for AI Adoption](https://www.industry.gov.au/publications/guidance-for-ai-adoption/our-approach)

### Canada - published, scoped

**[policies/canada/](policies/canada/)** - full policy, enterprise governance annex,
research note, and source register. Word versions in
[downloads](policies/canada/downloads/). Scoped honestly: federal PIPEDA plus
Quebec, with Alberta and British Columbia named as not held. Open gates are in the
[folder README](policies/canada/README.md).

There is no Canadian AI Act - the artificial intelligence bill died with Bill C-27
in January 2025 - and the third attempt at federal privacy reform, Bill C-36, had
first reading on 15 June 2026 and is relied on for nothing. Three findings shape
this edition. **The only enacted automated-decision duty in Canada is Quebec's**,
in force since 22 September 2023: inform, explain on request, and hear
observations through a person able to review - and it turns on the word
"exclusively", so the set makes that a recorded determination for every system
and applies the same rights to substantially automated decisions as a house
standard. The stricter of the two regimes is provincial, with a mandatory
officer, a privacy impact assessment for every new system, an assessment before
information leaves Quebec, and administrative penalties up to the greater of $10
million or 2% of worldwide turnover; the set applies the stricter rule everywhere.
And the commissioners have said that **an inference about a person is a
collection** requiring legal authority, and that public availability does not
make personal information free to take. Built on:

- [Personal Information Protection and Electronic Documents Act](https://laws-lois.justice.gc.ca/eng/acts/P-8.6/) -
  Justice Laws consolidation current to 21 June 2026: the ten principles,
  appropriate purposes, valid consent, access, and the breach report and record
  duties
- [Law 25 (S.Q. 2021, c. 25)](https://www.publicationsduquebec.gouv.qc.ca/fileadmin/Fichiers_client/lois_et_reglements/LoisAnnuelles/en/2021/2021C25A.PDF) -
  the official English annual statute, read for every provision of the
  private-sector Act it enacts: the person in charge, the incident regime, the
  privacy impact assessment, section 12.1, the profiling notice, the transfer
  assessment, the penalties, and the staged commencement
- [Bill C-36](https://www.parl.ca/DocumentViewer/en/45-1/bill/C-36/first-reading) -
  first reading text, read and not relied on
- The privacy commissioners'
  [Principles for responsible, trustworthy and privacy-protective generative AI technologies](https://www.priv.gc.ca/en/privacy-topics/technology/artificial-intelligence/gd_principles_ai/)
  (December 2023)

### Japan - published

**[policies/japan/](policies/japan/)** - full policy, enterprise governance annex,
research note, and source register. Word versions in
[downloads](policies/japan/downloads/). Open gates are in the
[folder README](policies/japan/README.md).

Japan's is a soft-law, innovation-first regime, and the set says so. Four findings
shape this edition. **Japan's AI Act binds no one and penalises nothing** - the AI
Promotion Act (Act No. 53 of 2025) sets principles, a national basic plan and an AI
Strategic Headquarters, and asks operators only to *endeavour* to use AI and cooperate
with government; it creates no operator obligation, no individual right and no penalty.
So **the binding law is the APPI**, which does not mention AI: purpose of use, no
wrongful acquisition, consent for sensitive information, security, leak reporting,
third-party and cross-border limits, and disclosure, correction and cessation all apply
to AI handling unchanged. The APPI gives no automated-decision right; **its lever
against harmful AI processing is the cessation right** - a person may demand a business
cease using, delete, or cease providing their data where the handling is likely to harm
their rights or interests - so the set builds the individual-facing duty on it and
supplies automated-decision explanation and human review as house standards from the
guidelines. And the AI-specific expectations are the voluntary METI/MIC AI Guidelines
for Business; a **2026 APPI amendment** (statistics/AI consent exception, under-16
rules, facial-feature-data duties, administrative monetary penalties) is decided and
expected in the Diet in spring 2026, stated and relied on for nothing. Built on:

- [Act on the Protection of Personal Information](https://www.japaneselawtranslation.go.jp/en/laws/view/4241/en) -
  the government English translation of Act No. 57 of 2003 as amended: the
  business-operator duties, the sensitive-information regime, and the cessation right
- [AI Promotion Act](https://www.japaneselawtranslation.go.jp/en/laws/view/5066/en) -
  the government English translation of Act No. 53 of 2025, read in full
- [AI Guidelines for Business v1.1](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/pdf/20240419_14.pdf)
  (METI and MIC, 2025) and its Appendix
- The Personal Information Protection Commission's
  [Outline of the System Reform Policy under the Triennial Review of the APPI](https://www.ppc.go.jp/en/)
  (January 2026), for the pending amendment

## 2. Classifying AI systems by risk

Every obligation in the EU AI Act hangs off one question: where does a given
system land in the Act's structure? The familiar four-tier pyramid answers it
badly, because the tiers are not exclusive and they do not commence together.
This part replaces the pyramid with five questions asked in order, so that a
real system comes out of the exercise with a defensible classification and the
date its duties actually bind.

**[classification/eu/](classification/eu/)** - the classification walkthrough,
a companion explainer on what applies today, worked examples for a bank and a
hospital, a research note, and a source register. Word versions in
[downloads](classification/eu/downloads/).

Built on the Artificial Intelligence Act as consolidated after the Digital
Omnibus:

- [Regulation (EU) 2024/1689, consolidated at 27 July 2026](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02024R1689-20260727) -
  the operative text: the prohibited practices, both routes into the high-risk
  category, the Annex III list read item by item, the transparency duties, and
  the commencement schedule in Article 113
- [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) -
  the Digital Omnibus on AI, which deferred the high-risk regime to December
  2027 and August 2028, narrowed the safety-component tests, and added two
  prohibitions that apply from December 2026

Commencement is where most published guidance still goes wrong, so every date
in this set is taken from Article 113 of the consolidated text rather than from
secondary reporting. The high-risk regime is deferred, not removed - the
walkthrough classifies systems now and records the date each duty lands.

## 3. Bias and fairness testing

"Fair" has at least three meanings, and they are arithmetically incompatible.
Are both groups approved as often? Are good customers wrongly refused as often?
Of those approved, do both repay alike? Whenever two groups genuinely differ in
the outcome being predicted, no threshold levels all three - a result proved in
2016 and 2017, not a property of any particular model. So the job is not to
find the fair model. It is to choose which criterion to level, record why
before the results are seen, and measure the cost to the other two.

**[fairness/](fairness/)** - the testing walkthrough with an eight-step
protocol and a blank record, a fully worked example on a synthetic bank's
credit scoring model, a research note, and a source register. Word versions in
[downloads](fairness/downloads/).

Every number in the worked example is reproducible: `fairness_testing_credit.py`
generates the 20,000 synthetic applicants, trains every model and prints every
published table, from a fixed seed. The dataset as generated is in the folder,
and the package versions used are in `requirements.txt`.

The example shows a credit model that never sees group membership, is properly
calibrated, and still approves one group 28 points less often while refusing
that group's good payers three and a half times as often. Levelling the
approval gap tips the third criterion instead: approved customers from one
group then default at 16% against 6%, and two identical scores get opposite
decisions. It also separates the two cases a single tipped test cannot tell
apart - a proxy feature that carries group membership but is not doing the
work, and the same feature carrying a historic manual penalty into a model
trained on past decisions.

Credit scoring is a listed high-risk use under Annex III of the EU AI Act. The
duty to examine training data for bias, and to keep the record, attaches to it
and is deferred to December 2027, not removed. The research note maps every
legal position to article and paragraph in the consolidated text of 27 July
2026, and records the correction the reading forced: the special-category
permission for bias testing was deleted from Article 10(5) and re-enacted as
Article 4a, extended to deployers and to systems that are not high-risk.

## 4. AI risk registers and model inventories

An inventory is a record of fact, and its test is completeness. A risk
register is a record of judgement, and its test is honesty. Keep both in one
spreadsheet and the judgement collapses into fact-keeping - every risk
"medium", every owner "IT". It controls nothing.

**[risk-register/](risk-register/)** - the walkthrough (why two records not
one, where each one fails on its own, an eight-step protocol, blank records),
a fully worked example on a synthetic retail group, a research note, and a
source register. The inventory and register ship as one Excel workbook
with a Read Me sheet, live summary counts, colour-coded severity bands,
blank templates, and formulas on the walkthrough's scale. Word versions in
[downloads](risk-register/downloads/).

The worked example's retail group thought it had two AI systems. Properly
discovered, it had six - four of them found by a source other than
procurement, including a shift-scheduling tool that had set rotas,
unreviewed, for fourteen months. Rating all six against the walkthrough's
scales produced twenty-four risks, four critical to the people affected -
including two AI-specific security risks (prompt injection, threshold
probing) written as harm statements rather than left to a separate IT
security register. Ranking the six systems by contract value - what the
group would lose - put the two highest-harm systems last; rating severity to
people and to the organisation in separate columns is what caught it.

Verified against the consolidated Artificial Intelligence Act of 27 July
2026 and NIST AI RMF 1.0, both held and hashed - see the source register for
verification dates and what is not held and therefore not asserted.

## 5. Impact assessments

An AI impact assessment asks one question before a system goes live: who
could this harm, and what do we do about it? Written down and answered, that
question is the assessment. In the UK the law asks for one, a data protection
impact assessment, whenever a model makes decisions with significant effects
on people or processes health data at scale. In the EU some firms owe a
second, a fundamental rights impact assessment under the AI Act, and it can
build on the first.

**[impact-assessments/](impact-assessments/)**: one Excel workbook with a Read
Me, a screening sheet that shows which assessment each AI system needs, a
DPIA and a FRIA written in full for a fictional insurer's underwriting model,
nine risks to people rated before and after the measures and linked to a
risk register, a live summary, and blank templates of every sheet.

The worked example's model reads a wearable's step count. Its design notes
called that lifestyle data; used to judge health risk, it reveals health
status, so the assessment treated it as health data and changed the lawful
basis, the consent and the retention before any customer saw a price. The
workbook also records two positions worth checking in the text itself: the
AI Act sets no fine of its own for a missing FRIA (Article 99(4) lists
Article 26, not Article 27), and a high-risk system already in service before
2 December 2027 is caught only if its design changes significantly
(Article 111(2)).

Checked against the consolidated Artificial Intelligence Act of 27 July 2026
and the UK GDPR as amended by the Data (Use and Access) Act 2025; the folder
README sets out what was read, when, and what is not yet held.


## 6. Vendor assessment

Most AI in a firm is bought, not built, and an AI tool is several companies
deep: the vendor's product, the foundation model inside it (usually made by
another company), the cloud it runs on, the vendor's subprocessors, and the
firm's own data at the centre. A vendor assessment asks what sits in each
layer before anyone signs, and turns every gap into a contract clause. A
vendor can pass normal security due diligence and still be a risk: that review
checks the vendor, not the AI inside it. Most data
protection laws leave the buyer responsible for the vendor it chooses; under
UK GDPR, for example, it may only use a processor that provides sufficient
guarantees.

**[vendor-assessment/](vendor-assessment/)**: one Excel workbook with a Read
Me, 34 questions across the five layers and the firm's own duties, each marked
standard due diligence or AI-specific, with a plain reason written to hold in most jurisdictions, the UK and EU legal basis, a
column for your own jurisdiction's law, and the clause the contract needs, a worked example for
a fictional law firm buying a generative AI contract-review tool, a live
status and decision (sign, sign with conditions, or do not sign yet), and a
blank template with its own summary.

In the worked example the standard questions raised no Reds; all three gaps
that would have stopped signing were AI-specific (prompts, documents and
outputs kept in logs for 90 days, the model provider keeping prompts for up
to 30 days for abuse monitoring, and default terms allowing "service improvement" use of client
content), all fixed in the contract. It also records a position worth
checking in the text itself: reviewing contracts for clients is not a
high-risk use under the EU AI Act, and the model provider owes its
documentation to the vendor (Article 53(1)(b)), not to the buyer. The
buyer's leverage is the contract.

The UK and EU column is the verified worked example; other jurisdictions
may be added as their texts are checked. Checked
against the UK GDPR as amended by the Data (Use and Access) Act 2025
(transfers now sit in Article 44A) and the consolidated Artificial
Intelligence Act of 27 July 2026; the folder README sets out what was read,
when, and what is not covered.

## 7. Incident response

Many AI incidents have no attacker and no breach: the AI follows instructions
hidden in content, or a model update quietly changes what it does. The usual
triggers do not fire, and the usual steps fail: the same input can give a
different answer, the model belongs to the provider, and the evidence may
already be deleted. One incident can start several reporting clocks at once,
or none, and the firm still has to act.

**[incident-response/](incident-response/)**: one Excel workbook with ten
incident types marked standard or AI-specific, a severity scale, a "which
clocks start?" sheet (plain reasons, the UK and EU basis, and a column for
your own jurisdiction's law), an hour-by-hour log with a live clock tracker,
a post-incident review, and blank templates.

The worked example is a fictional GB electricity supplier and its EU
subsidiary running one customer-service AI agent. Hidden instructions in an
email make the agent disclose another customer's details and approve refunds:
a breach report to the Information Commission within 72 hours, a
precautionary NIS2 early warning from the EU subsidiary within 24 hours, not a
UK NIS incident because electricity supply was not affected, and no EU AI Act
clock because the agent is not high-risk. A second incident, an unannounced
model update that changes answers on payment hardship, starts no reporting
clock under the laws checked, and the firm acts anyway.

Checked against the UK GDPR as revised to 30 September 2026, the UK NIS
Regulations 2018, NIS2 and the consolidated Artificial Intelligence Act of
27 July 2026; the folder README sets out what was read, when, and what is not
covered.

## 8. Human oversight in practice

A human in the loop is not oversight unless that person can catch the AI's
mistakes and stop it. Most organisations can show that a person approves every
AI output; few can show that the person would notice when the AI is wrong.

**[human-oversight/](human-oversight/)**: one Excel workbook with eleven
oversight design checks (the five capabilities the EU AI Act requires, the
competence, training, authority and support a deployer must give, and two UK
checks), five measures calculated from the logs, seeded tests, a stop drill,
actions with owners and re-tests, and blank templates.

The worked example is a fictional hospital whose emergency triage tool sets
patient priority and a clinician approves every case. The review log shows
about 400 cases a shift at about 4 seconds each, and about 1 override in 300.
Twenty planted errors: the reviewers catch 3. A stop drill takes 47 minutes,
because only the vendor can switch the tool off. Nobody was careless: the
design made agreeing the fastest option, so the fix is to the design.

Checked against the consolidated Artificial Intelligence Act of 27 July 2026,
the EU medical device regulation as consolidated to 19 July 2026, the UK GDPR
as revised, and the NHS clinical safety standard's legal basis; the folder
README sets out what was read, when, and what is not covered.

## Formats

Markdown files are canonical. Word versions of each document are in the
`downloads/` folder beside them, regenerated from the Markdown on change.

## Licence

Documents are licensed under [CC BY 4.0](LICENSE.md) - use them, adapt them,
share them, with attribution.

## Feedback

Use it. Tell me what to improve - issues and pull requests welcome.

---

*Narendra Karki - CISSP | CISM | CISA | CAISP | CMCPSE*
*ORCID: 0009-0002-5757-8615*

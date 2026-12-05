---
id: c14
title: "Visualisation, Reporting and Use"
level: "L2"
hours: 12
prerequisites:
  - c11
  - c12
  - c13
outcomes:
  - "Choose chart forms that match the question, the data type and the audience."
  - "Apply honesty checks to axes, denominators, disaggregation and uncertainty before any product is published."
  - "Produce a decision-ready product set: a dashboard view, a two-page brief and a donor report section."
  - "Run a data use routine that ties each product to a named forum, decision owner and recorded follow-up."
verified_on: "2026-12-05"
sources:
  - "https://www.oecd.org/en/publications/development-co-operation-tips-tools-insights-practices_be69e0cf-en/managing-for-sustainable-development-results_8e326a5d-en.html"
  - "https://handbook.corehumanitarianstandard.org/en/chs/2024"
  - "https://www.unevaluation.org/2016-Norms-and-Standards"
datasets_used:
  - hh_panel
  - wash_sensors
gate: "G3"
---

# C14: Visualisation, Reporting and Use

## 1. Why this matters (MMT scenario)

MMT now holds an analysed panel result (c11), a set of qualitative themes (c12) and a working monitoring routine with live quality flags (c13). The problem has changed: the evidence exists, but it sits in four packs that nobody outside the MEAL team opens. The Programme B dashboard was designed by someone who liked gauges, so managers scroll past it. The donor report buries the confidence interval in an annex, and a county official quotes the income effect as if every household gained the same amount. Visualisation, reporting and use is where the whole MEAL system earns its budget: the evidence must reach the right audience, in an honest form, at the moment of decision, with a record of what was decided. A product nobody uses is not communication; it is decoration with a file name.

## 2. Definitions

- **Audience-first design:** Starting each product from the decision the audience must make, rather than from the data the team happens to hold.
- **Chart form:** The type of visual chosen for a question, such as a line for change over time or an interval plot for an estimate with uncertainty.
- **Honest axis:** An axis that does not distort magnitude, for example bars that start at zero when the claim is about size.
- **Denominator:** The base on which a percentage or rate rests, always shown with the number.
- **Disaggregation:** Breaking results down by category such as county or sex, with cell sizes kept safe from re-identification.
- **Dashboard:** A standing visual summary of routine indicators designed for a recurring management decision.
- **Brief:** A short document, here two pages, that carries one decision, the evidence for it and the caveats.
- **Donor report:** The formal accountability product that presents results, limitations and obligations to the funder.
- **Caveat:** A stated limit on interpretation, such as an assumption, a seasonal context or an open exception.
- **Data use routine:** The scheduled forum where evidence is considered, the decision owner who acts on it, and the follow-up that is checked.
- **Decision log:** The dated record of decisions taken on evidence, their owners and what happened next.
- **Evidence pack:** The bundle of analysis pack, qualitative report, QA summary and products that supports one decision forum.

## 3. Core theory

### 1. Start with the audience and the decision

Every product begins with two questions: who decides, and what do they need to decide? For MMT the audiences differ. Programme management decides whether to extend the grazing-plan package; it needs the effect estimate with its interval and the open exceptions. Conservancy committees decide how to revise plans; they need themes and plain-language summaries in accessible formats, not model notation. The donor decides whether performance is on track; it needs the canonical results, limitations and the reporting calendar honoured. Programme B management decides maintenance priorities; it needs the flag shares and the exception list. Audience-first design names the forum and the decision before opening a charting tool, and accepts that the same evidence is packaged differently for each.

### 2. Match the chart form to the question

Chart forms are answers to question types. Change over time calls for a line; comparison across categories calls for bars starting at zero; a distribution calls for a histogram or box form; an estimate with uncertainty calls for a point with interval whiskers; composition at one point in time can be a stacked bar, and only rarely a pie. The hh_panel result is a case in point: KES 1,510.69 with a 95 percent interval of KES 1,053.97 to KES 1,967.41 belongs in an interval plot with a reference line at zero, because the decision-relevant question is whether zero is compatible with the data. The wash flags, 1,148 pass, 83 review and 29 fail of 1,260 sensor-days, are composition, and a stacked bar per borehole shows both the shares and where the exceptions cluster. A chart whose form does not fit its question misleads even when every number in it is correct.

### 3. Honest axes, denominators and uncertainty

Honesty checks run before publication. Axes: bars that encode magnitude start at zero; a truncated axis exaggerates change and is only acceptable when the visual encodes position, such as a dot plot, and the truncation is visible and labelled. Denominators: 91.1 percent pass means 1,148 of 1,260 sensor-days, and the denominator is printed with the number. Missing data and exclusions are stated: 83 review and 29 fail rows are shown, not deleted. Uncertainty: the interval travels with the estimate in every product, and the caption carries the HC1 robust SE of KES 233.02 and the note that the claim holds under the parallel-trends assumption. Disaggregation follows the c11 rules: county and household_head_sex breakdowns are allowed when cells stay large enough to protect households from re-identification.

### 4. Product types and the MMT reporting calendar

Three product families cover MMT's obligations. The dashboard is a standing view for a routine decision: for Programme B, the quarterly dashboard is due within 15 calendar days of quarter-end (PROVISIONAL simulation assumption) and covers the borehole stream. The brief is a two-page decision document for management or a committee: one question, one headline, the chart that answers it, caveats and the recommendation. The donor report is formal accountability: for Programme C, six-month progress reports fall on 30 June and 31 December (PROVISIONAL simulation assumption), and the report presents results beside their limitations rather than in an annex. A schedule that cannot be verified against a signed agreement is published as provisional, never as fact.

### 5. Data use routines: from product to decision

A product is finished when a decision uses it, not when it is formatted. The data use routine connects each product to a forum with a fixed rhythm: the quarterly Programme B review receives the dashboard; the conservancy review receives the brief and the themes; the grant management meeting receives the donor report draft. Each forum works from an evidence pack, and each decision is written into the decision log with its owner, date and follow-up. Follow-up is checked at the next meeting: if the log said BH04's exceptions would be resolved before the next quarter, the next meeting asks for the resolution record. Without the log and the check, meetings become briefings, and the organisation mistakes attention for use. The routine also closes the loop the CHS commitments expect: findings, including community feedback, return to the people who provided them.

### 6. Retire what nobody uses

Dashboards multiply because building them is easy and deleting them is awkward. Once or twice a year, audit every product: who receives it, what decision it informed, and whether the decision log shows any trace of it. A product with no forum, no owner and no recorded use is retired, and the space goes to a format the audience actually reads. MMT's gauge-heavy dashboard is a candidate for replacement by a one-page exception view, because managers scan it only for exceptions. Retiring a product is not a failure; it is evidence that the team measures use rather than output. The same audit catches the reverse risk: a decision taken repeatedly without evidence shows where a product is missing.

## 4. Worked examples

**Example 1: the DiD result as a decision-ready brief.** Audience: Programme A management, deciding whether to extend the package next season. The brief carries one chart: a dot for the DiD estimate of KES 1,510.69 with whiskers spanning the 95 percent interval of KES 1,053.97 to KES 1,967.41 and a labelled reference line at zero. The caption reads: HC1 robust SE KES 233.02; 400 households, two rounds, 200 per treatment by round cell; interpretation holds under the parallel-trends assumption. A second panel shows the arm-level changes (treatment KES 8,144.34 to KES 9,965.52; comparison KES 8,317.77 to KES 8,628.27) so readers see the double change. The recommendation names the decision, and the caveat panel states what the design cannot answer. The lower bound, roughly KES 1,054, is discussed in the text, because a decision that only pays off above KES 1,500 must know the interval includes smaller values.

**Example 2: the Programme B quarter dashboard.** The dashboard view for the quarter covers 1 July to 28 September 2026 (simulation assumption) and 1,260 sensor-days across 14 boreholes, with 14 of 14 boreholes reporting daily, so completeness is 1,260 of 1,260 expected rows. The headline is a stacked bar per borehole of pass, review and fail, with the quarter totals printed: 91.1 percent pass, 6.6 percent review, 2.3 percent fail. A companion exception panel lists BH04 and BH05 with 12 non-pass days each, the maximum recorded downtime of 10.59 hours, and the named owner of each open exception. The footer states the deadline rule, within 15 calendar days of quarter-end (PROVISIONAL simulation assumption), and lists what remains unresolved. The dashboard is reviewed in a fixed forum; the decision log records the maintenance priorities set that week.

## 5. Diagram

![Accessible conceptual diagram for Visualisation, Reporting and Use. The visual summarises the path from audience to decision and back; editable Mermaid source is in curriculum/mastery/diagrams/c14.mmd.](diagrams/c14.svg)

```mermaid
flowchart LR
  A[Question and audience] --> B[Choose honest chart]
  B --> C[Check axes and denominators]
  C --> D[Draft the product]
  D --> E[Peer and community review]
  E --> F[Publish with caveats]
  F --> G[Use routine and decisions]
  G --> H[Decision log updated]
  H --> A
  X[Uncertainty and limits] -. stated .-> F
```

## 6. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Pie charts for every result | Chart form chosen by habit, not question. | Match form to question: lines for change, bars for comparison, intervals for estimates. |
| A 4 percent change looks enormous | Truncated bar axis exaggerates magnitude. | Start magnitude bars at zero; label any position-based exception. |
| "91.1 percent pass" floats without a base | Denominator omitted from the number. | Print numerator and denominator: 1,148 of 1,260 sensor-days. |
| Interval appears only in an annex | Uncertainty treated as a technical footnote. | Carry SE and interval with the estimate in every product and caption. |
| Dashboard updated monthly but opened yearly | No forum, owner or decision attached. | Bind each product to a forum and decision log entry, or retire it. |
| Findings never return to communities | Use routine flows only upward. | Schedule feedback in accessible formats and record it in the decision log. |

## 7. Lab brief

Produce a decision-ready visualisation and reporting pack for MMT. Include one Programme B dashboard view for the 1 July to 28 September 2026 window (simulation assumption) showing flag shares with denominators, per-borehole composition, exceptions and open items; one two-page brief for Programme A management built around the DiD chart with the 95 percent interval, the HC1 robust SE of KES 233.02 and an explicit recommendation; and one donor report section that presents results beside their limitations. Each product names its audience, decision, forum and owner, and the pack closes with a data use routine mapping every product to a forum and a decision log entry.

## 8. Ethics and safeguards

All examples and organisations in this course are fictional. Use synthetic data only. Visualisation is an ethical act: a truncated axis, an unlabelled denominator or a deleted exception row can change what decision-makers do to real people, so honesty checks precede publication. Never publish disaggregated results that could identify a household or expose a complainant, and apply the c10 protection rules to every product, including the dashboard's exception panel. Community-facing products use accessible formats and languages, and findings, including uncomfortable ones, flow back to the people who contributed them. Label every unverified date or schedule as a PROVISIONAL simulation assumption. Do not overclaim: the interval travels with the estimate, the parallel-trends assumption is stated, and limitations sit beside results, not in an annex. MEAL staff never include safeguarding cases or identifiable complaint details in any product; those matters stay inside the authorised referral pathway.

## 9. Checkpoint and next step

- [ ] I can design products audience-first, with a named decision, forum and owner for each.
- [ ] I can choose honest chart forms and apply axis, denominator and uncertainty checks.
- [ ] I can run a data use routine with a decision log and retire products nobody uses.
- [ ] I have checked the source links and recorded any version-sensitive requirements.

**Next:** G3. Complete the lab before moving on.

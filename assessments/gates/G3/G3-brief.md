# G3: Analyst Gate

## Purpose

Demonstrate that you can analyse, quality-assure and communicate MMT evidence. G3 assesses chapters c11 to c14: the hh_panel analysis pack, the qualitative analysis report, the monitoring QA routine and the decision-ready visualisation and reporting pack. It is a performance assessment, not a recall quiz. Your submissions must show numbers with their uncertainty, exceptions with their owners, themes with their evidence and products with their decisions.

## Scenario facts

MMT is a fictional Kenyan NGO with HQ in Nairobi and field offices in Marsabit and Lodwar, 64 staff and three grants. Programme A is Rangelands and Conservancy Livelihoods in Marsabit and Laikipia, a EUR 2.4 million grant for 2026-2029 with a MEAL budget ceiling of 7 percent (EUR 168,000). The scenario includes 40 percent of target areas with unreliable connectivity, two donor audits due across the organisation, politically sensitive county relationships and low female representation in conservancy committees. Programme B covers WASH boreholes with a quarterly dashboard due within 15 calendar days of quarter-end (PROVISIONAL simulation assumption). Programme C reports six-monthly on 30 June and 31 December (PROVISIONAL simulation assumption).

The hh_panel dataset holds 800 rows for 400 households across two rounds, with 200 households per treatment by round cell. The recomputed difference-in-differences estimate on income_kes is KES 1,510.69 with an HC1 robust standard error of KES 233.02 and a 95 percent confidence interval of KES 1,053.97 to KES 1,967.41. The plots_transects dataset holds 96 plots across two seasons (192 plot-season records) with bare_ground_pct and perennial_grass_pct. A plot meets the recovery threshold only when bare ground is below 20 percent AND perennial grass cover is at least 35 percent; the threshold is a programme convention, not a universal ecological standard, measured by line-point intercept with 3 transects x 100 points per plot. The wash_sensors dataset holds 1,260 rows: 14 boreholes across 90 days from 1 July 2026 (simulation assumption), with quality_flag pass, review or fail. The fgd_transcripts folder holds six transcripts: three English and three Swahili.

## Required submissions

1. **hh_panel analysis pack:** validation and cleaning log; descriptive table of income_kes by treatment arm and round with counts, means and spread; the difference-in-differences estimate with the HC1 robust standard error of KES 233.02 and the 95 percent confidence interval of KES 1,053.97 to KES 1,967.41; and a limitations memo naming the parallel-trends assumption, seasonal and price confounders, and what the design cannot answer.
2. **Qualitative analysis report:** transcription and translation log with back-translation notes for the Swahili transcripts; a code frame with dated definitions separating deductive starters from inductive additions; at least three theme statements with supporting passages across both languages and at least one negative case; an inter-coder check record; and a quote register with participant label, language, translation status and consent basis.
3. **Monitoring QA routine:** monthly calendar with owners and dates for the plots and wash_sensors streams; validation rules applied at submission; spot-check and back-check protocol; an exception log covering the wash_sensors review and fail rows and plots completeness, with owners, resolutions and annotations; and a tracker summary reporting timeliness, completeness and quality flags with denominators.
4. **Visualisation and reporting pack:** one Programme B dashboard view showing completeness, flag shares with denominators, per-borehole composition and open exceptions; one two-page brief for Programme A management built around the DiD chart with its interval; and one donor report section that presents results beside their limitations. Each product names its audience, decision, forum and owner.
5. **Integration and use note:** 500-800 words connecting the four packs to named decisions, forums and owners; stating what each design cannot support; describing what evidence would trigger re-analysis before the next report.

## Canonical analysis results

| Item | Value |
|---|---|
| hh_panel structure | 800 rows, 400 households, two rounds, 200 per treatment x round cell |
| DiD estimate on income_kes | KES 1,510.69 |
| HC1 robust standard error | KES 233.02 |
| 95 percent confidence interval | KES 1,053.97 to KES 1,967.41 |
| wash_sensors window | 14 boreholes x 90 days from 1 July 2026 (simulation assumption) |
| wash_sensors quality flags | 1,148 pass, 83 review, 29 fail of 1,260 rows |
| plots_transects | 96 plots x 2 seasons, 192 plot-season records |
| Recovery threshold convention | Bare ground below 20 percent AND perennial grass at least 35 percent |
| plots transects method | Line-point intercept, 3 transects x 100 points per plot |
| fgd_transcripts | 6 transcripts: 3 English, 3 Swahili |

Programme A context: Outcome 1 target is 55 percent of monitored plots meeting the recovery threshold from a 22 percent baseline; Programme B dashboard deadline is within 15 calendar days of quarter-end (PROVISIONAL simulation assumption). Describe analysis methods conceptually and never invent software outputs.

## Assessment rubric

| Criterion | Weight | Pass evidence |
|---|---:|---|
| Analysis pack integrity | 25% | The cleaning log reproduces every correction; descriptives carry counts and spread; the DiD, SE and interval match the canonical values exactly. |
| Interpretation and causal discipline | 20% | Claims stay within the two-round, two-arm design; uncertainty is interpreted correctly; the parallel-trends assumption and limits are explicit. |
| Qualitative rigour and ethics | 15% | The code frame is applied consistently; translation is checked; the inter-coder record exists; quotes are used with consent, context and translation status. |
| Monitoring QA and exception management | 15% | Validation rules, spot checks and back-checks are specified; every flagged or missing record has an owner and an outcome; nothing is deleted silently. |
| Visualisation honesty and audience fit | 15% | Chart forms fit their questions; axes and denominators are honest; uncertainty travels with estimates; each product fits its named audience and forum. |
| Communication and auditability | 10% | Artefacts are dated, traceable and usable by a reviewer without verbal explanation; the decision log links products to decisions. |

**Pass rule:** 70 percent overall AND no critical failure. Critical failures are: a causal claim beyond what the design supports; an estimate reported without its uncertainty; a misleading axis or a percentage without a denominator; review or fail rows deleted without a documented exception record; or a quote used without consent basis, context or translation note.

## Reviewer questions

- What does the analysis conclude at the lower bound of the interval, KES 1,053.97, and which decision changes at that bound?
- Which rows did you flag or exclude, who resolved them, and how is that visible to a reader of the dashboard?
- How did you verify the Swahili translations before quoting, and what did the back-translation checks find?
- Which forum receives each product, who owns the decision it supports, and what follow-up is recorded in the decision log?
- Where could a truncated axis, an unlabelled denominator or a hidden exception mislead your audience?
- What evidence would cause you to re-run the analysis before the next report?

## Submission checklist

- [ ] All five artefacts are submitted.
- [ ] The DiD estimate, standard error and interval match the canonical values exactly.
- [ ] Every percentage shows its numerator and denominator.
- [ ] Every excluded or flagged record has an exception entry with an owner and an outcome.
- [ ] Translation, back-translation and inter-coder checks are documented.
- [ ] Each product names its audience, decision, forum and owner.
- [ ] All unverified dates and schedules are labelled PROVISIONAL simulation assumptions.
- [ ] Version, author and review date are recorded.

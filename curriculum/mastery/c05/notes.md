---
id: c05
title: "Indicators"
level: "L1"
hours: 10
prerequisites:
  - c03
  - c04
outcomes:
  - "Apply the eight indicator quality tests of unit, numerator, denominator, baseline, target, source, frequency and owner to each Programme A result."
  - "Choose correctly between absolute numbers, percentages and rates, and state the denominator for every percentage reported."
  - "Pair leading and lagging indicators into a monitoring rhythm that supports timely management decisions."
  - "Identify Goodhart risks and attach a verification check to every indicator that could be gamed."
  - "Register indicators in a PIRS with disaggregation, verification steps and version control."
verified_on: "2026-12-05"
sources:
  - "https://www.oecd.org/en/publications/development-co-operation-tips-tools-insights-practices_be69e0cf-en/managing-for-sustainable-development-results_8e326a5d-en.html"
  - "https://legalinstruments.oecd.org/public/doc/141/body-text.en.html"
  - "https://handbook.corehumanitarianstandard.org/en/chs/2024"
datasets_used:
  - plots_transects
  - scouts_assessments
gate: null
---

# C05: Indicators

## 1. Why this matters (MMT scenario)

Programme A carries six approved results, from "conservancies with approved and enforced seasonal grazing plans 0 to 8" to the impact statement "FCS acceptable 41% to 60%". A result becomes manageable only when it is converted into an indicator with a defined unit, formula, baseline, target, source, frequency and owner. In MMT's Marsabit office the same achievement can be reported three different ways: "we trained 120 scouts", "47 scouts are certified" and "39 percent of trainees certified". Each number is true, but only a registered indicator decides which one tracks the logframe, who collects it, how often, and what quality checks protect it. Without that discipline, targets drift and the 2026-2029 results chain cannot be evidenced. This chapter turns the Programme A results chain into quality-tested indicators, using the transect system behind Outcome 1 and the assessment file behind Output 1.2 as working material.

## 2. Definitions

- **Indicator:** A defined variable that tracks progress toward a result, fixed by a unit, a formula, a baseline, a target, a source, a frequency and an owner.
- **Numerator:** The top of an indicator formula: the count of cases that meet the defined condition.
- **Denominator:** The bottom of the formula: the population at risk of being counted, which gives the numerator its meaning.
- **Baseline:** The measured starting value of an indicator before or at the start of implementation, against which change is judged.
- **Target:** The committed value an indicator should reach by a stated date.
- **Data source:** The instrument, file or record from which an indicator's values are produced, described precisely enough to be audited.
- **Frequency:** How often an indicator is collected and reported.
- **Leading indicator:** An indicator that moves before the outcome it supports and gives early warning of progress or trouble.
- **Lagging indicator:** An indicator that confirms an outcome only after the change has occurred, often slowly.
- **Disaggregation:** Reporting an indicator separately for defined groups, such as sex, county or conservancy, so averages do not hide inequality.
- **Goodhart effect:** The distortion that appears when a measure becomes a target and people optimise the measure rather than the result it was meant to represent.
- **PIRS:** Performance Indicator Reference Sheet, the registration document recording an indicator's definition, formula, targets, source, frequency, owner and limitations.

## 3. Core theory

### 1. Eight tests every indicator must pass

Before an indicator enters the MMT system it must survive eight tests. Unit: what exactly is counted, in what measure. Numerator: which cases qualify, stated as a decision rule. Denominator: which population the numerator is compared with. Baseline: the measured starting value. Target: the committed value and date. Source: the instrument or file that produces the value. Frequency: how often it is collected and reported. Owner: the named person accountable for quality and use. Output 1.2, "scouts scoring at least 80% on field competency test 0 to 120", passes only when each test is answered: the unit is persons; the numerator is trainees scoring at least 80; the denominator is assessed trainees; the source is the scouts_assessments file; the frequency follows each training cohort; the owner is the named MEAL officer. An indicator that fails any test produces arguments at reporting time.

### 2. Absolute numbers, percentages and rates

The Programme A results deliberately mix forms. Output 1.1 is an absolute number, 0 to 8 conservancies, because the programme works with a known, small set of conservancies and each one is a distinct achievement. Outcome 1 is a percentage of monitored plots, 22% to 55%, because plots are numerous and the programme cares about the share improving. A rate adds a time or population denominator, such as revenue postings published per quarter. The choice is not cosmetic. Absolute numbers can grow without progress if the denominator grows; percentages can hide small denominators, so 3 of 4 plots is 75 percent but says very little; a rate without a defined period cannot be compared across quarters. Every reported percentage must show its denominator, and every rate must show its period.

### 3. Leading and lagging indicators

Ecological recovery is slow, so Outcome 1 alone cannot tell a quarterly meeting whether the programme is on track. MMT therefore pairs lagging outcome indicators with leading output indicators. Output 1.2, certified scouts, moves first: competent scouts produce credible plot observations, which feed the review process that may later shift plot condition. Output 2.1, conservancies publishing quarterly revenue postings, leads Outcome 2, members reporting transparent revenue distribution, because visible postings precede any perception of transparency. Watch leading indicators monthly or quarterly for early warning; review lagging indicators seasonally for confirmation. A leading indicator that improves while its lagging partner stays flat is a warning that the mechanism, not just the activity, needs examination.

### 4. Disaggregation decided before collection

Averages flatter. A 39 percent certification rate that combines 30 female and 90 male trainees can conceal a much lower rate for women, which matters given low female representation in conservancy committees. Disaggregation axes for Programme A include sex, county, conservancy and intervention or comparison zone. The decision belongs in the PIRS, fixed before data collection, because the source file must carry the variables: the scouts_assessments file includes sex and conservancy, and the household panel includes county and household head sex. Disaggregation is also a safeguard duty: categories that isolate very small groups can expose individuals, so each PIRS states a minimum cell size rule for public reporting.

### 5. Goodhart effects and how to blunt them

When a measure becomes a target, teams can raise the number without producing the result. Training can drill the species identification score without building field competence. Grazing plans can be approved without being enforced, which is exactly why Output 1.1 is worded "approved and enforced". Revenue postings can be published where nobody reads them. These risks are not excuses for weaker measurement; they are reasons for layered verification. Each MMT indicator should carry at least one check that the number reflects reality: field spot checks against a sample of records, paired indicators that are hard to game in the same direction, mixed-method verification through community discussion, and trend reviews that ask whether movement is plausible given the context.

### 6. The indicator registration sheet

A PIRS turns an indicator from a sentence into a governed object. MMT's sheet records: the result statement and result level; the indicator wording; unit, numerator, denominator and the exact decision rule; baseline and yearly targets; disaggregation axes and minimum cell size; data source and collection method; collection and reporting frequency; responsible owner and quality checks; known limitations; and a version date. Once registered, the definition can change only through a documented revision with a reason, an approver and a note on comparability, which blocks the mid-year redefinition common in audit findings.

### 7. Test computability before adoption

An indicator is fit for use only if the team can compute it from real files within the available budget. Before registering, run the formula against the actual source: the plots_transects file must carry bare_ground_pct and perennial_grass_pct at plot and season level for Outcome 1; the scouts_assessments file must carry attendance_pct, the identification score and the certification rule for Output 1.2. If the source cannot produce the indicator, either fix the source or change the indicator before the logframe is signed. This test also connects to c06: a collection unaffordable within the 7 percent MEAL ceiling is a wish, not a plan.

## 4. Worked examples

Worked example 1: computing Outcome 1 from the transect file. The recovery threshold is a programme convention: bare ground below 20 percent AND perennial grass cover at least 35 percent, measured by line-point intercept with 3 transects x 100 points per plot. In the synthetic training file plots_transects.csv, 96 unique plots appear across two seasons, one row per plot and season. In the 2026-dry season, 4 of 96 plots meet both conditions, giving 4.2 percent; in the 2027-wet season, 20 of 96 meet both conditions, giving 20.8 percent. The formula fixes the numerator (plots meeting both conditions), the denominator (plots monitored that season) and the AND rule: a plot with 18 percent bare ground but 30 percent grass cover fails. The approved logframe values remain 22% to 55%; this file is training data for practising the computation, not the official baseline measurement.

Worked example 2: computing Output 1.2 from the assessment file. In scouts_assessments.csv, 120 trainees appear once each. 57 trainees scored at least 80 on species identification and 90 attended at least 80 percent of sessions, but only 47 satisfy both conditions, so the certification rule yields 47 certified trainees, or 39.2 percent of the 120 assessed. Disaggregated, 11 of 30 female trainees (36.7 percent) and 36 of 90 male trainees (40 percent) are certified. Two lessons follow. First, an AND-rule indicator always counts fewer cases than either component alone, so reporting 57 or 90 as the indicator would overstate performance. Second, the logframe wording counts "scouts scoring at least 80% on field competency test" toward a target of 120, so the PIRS must state whether attendance is part of the operational rule; otherwise the field team and the logframe will report different numbers.

## 5. Diagram

![Accessible conceptual diagram for Indicators. The visual summarises the chapter framework; editable Mermaid source is in curriculum/mastery/diagrams/c05.mmd.](diagrams/c05.svg)

```mermaid
flowchart LR
  R[Logframe result] --> U[Define unit and formula]
  U --> B[Baseline and target]
  B --> S[Source and method]
  S --> F[Frequency and owner]
  F --> Q[Quality tests]
  Q --> G[Gaming check]
  G --> P[Register in PIRS]
  P --> C[Collect and report]
  C --> V[Review and revise]
  V --> U
```

## 6. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Activity counts reported as outcome progress | The indicator measures delivery rather than change. | Re-register the indicator at the correct result level with a change-based formula. |
| A percentage is reported with no denominator | The formula was never fixed in a PIRS. | Record numerator, denominator and source, and report both numbers together. |
| Two offices report different values for one indicator | Units, thresholds or certification rules were never standardised. | Register one decision rule, one source and one owner in the PIRS. |
| The number improves while the result does not | Goodhart gaming: the measure has become the target. | Add independent verification, paired indicators and mixed-method checks. |
| Disaggregation requested after results arrive | The source file lacks the needed variables. | Fix disaggregation axes in the PIRS before collection and carry the variables. |
| Baseline quoted from memory in month 18 | No measured baseline was ever taken. | Mark the indicator as lacking a baseline, plan a measurement, and never invent one. |

## 7. Lab brief

Build a complete indicator registration set (PIRS) for Programme A. For each of the six approved results, register an indicator that passes all eight quality tests (unit, numerator, denominator, baseline, target, source, frequency, owner), states whether it is leading or lagging, fixes its disaggregation axes and minimum cell size, and records one Goodhart risk with a matching verification check. Test computability by computing the Outcome 1 threshold rule on the plots_transects file and the certification rule on the scouts_assessments file, and record the values you obtain.

## 8. Ethics and safeguards

All examples and organisations in this course are fictional. Use synthetic data only. Do not place real beneficiary information, identifiable complaints or safeguarding disclosures in routine MEAL trackers or learning exercises. MEAL staff do not investigate safeguarding allegations. Follow the organisation's authorised, survivor-centred referral pathway and restrict access to authorised personnel. Indicator data can expose people: assessment scores, certification lists and disaggregated results are personal or quasi-personal data, so report aggregates, apply minimum cell sizes and never publish small-cell breakdowns that could identify an individual. Report denominators alongside percentages and explain missing data. State thresholds, such as the recovery threshold, as programme conventions rather than universal standards. Do not claim causality beyond the strength of the design and evidence.

## 9. Checkpoint and next step

- [ ] I can apply the eight quality tests to any result without prompting.
- [ ] I can produce the lab artefact and defend its assumptions.
- [ ] I can identify at least one limitation and explain how it affects a decision.
- [ ] I have checked the source links and recorded any version-sensitive requirements.

**Next:** c06. Complete the lab before moving on.

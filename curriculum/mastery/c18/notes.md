---
id: c18
title: "Economic Evaluation and Value for Money"
level: "L3"
hours: 12
prerequisites:
  - c11
  - c15
outcomes:
  - "Build an ingredient-based cost model for an MMT programme component and compute a defensible cost per output."
  - "Compute and interpret cost per outcome using the hh_panel DiD result, stating attribution and transferability limits."
  - "Distinguish economy, efficiency, effectiveness and equity, and apply all four in a value for money judgement."
  - "Present value for money findings with labelled assumptions, equity analysis and no false precision."
verified_on: "2026-12-05"
sources:
  - "https://legalinstruments.oecd.org/public/doc/141/body-text.en.html"
  - "https://www.oecd.org/en/publications/development-co-operation-tips-tools-insights-practices_be69e0cf-en/managing-for-sustainable-development-results_8e326a5d-en.html"
  - "https://www.unevaluation.org/2016-Norms-and-Standards"
datasets_used:
  - hh_panel
  - scouts_assessments
gate: "G4"
---

# C18: Economic Evaluation and Value for Money

## 1. Why this matters (MMT scenario)

The MMT board is preparing for two donor audits and has asked a hard question: does Programme A deliver value for money? The temptation in the room is to point at the MEAL budget ceiling of EUR 168,000, 7 percent of the EUR 2.4 million grant, and declare thrift. That answer is wrong twice over. First, value for money is judged against results, not against the modesty of the measurement function; a cheap monitoring system around an ineffective programme is not good value. Second, a value for money claim inherits every weakness of the results it uses: if the income gain rests on the difference-in-differences estimate of KES 1,510.69 and its parallel trends assumption, the cost per outcome rests on the same sand. This chapter teaches the discipline of economic evaluation in MMT's own arithmetic: the scout certification pipeline with 120 trainees and a dual certification rule, and the household income effect with its confidence interval and caveats.

## 2. Definitions

- **Economic evaluation:** The structured comparison of the costs of an intervention with the value of its consequences, relative to alternatives.
- **Value for money:** A judgement about how well resources are used, commonly organised through the four Es: economy, efficiency, effectiveness and equity; frameworks vary by donor, so verify the current framework at use time.
- **Economy:** Acquiring the inputs the programme needs at the right quality for the lowest reasonable cost.
- **Efficiency:** Converting inputs into outputs and results with minimal waste.
- **Effectiveness:** Achieving the intended outcomes and objectives.
- **Equity:** How costs and benefits are distributed across groups, including who is reached and who is left out.
- **Ingredient-based costing:** Listing every input an activity consumes, pricing each ingredient, and summing to a total activity cost.
- **Unit cost:** Total cost divided by a defined count of outputs or participants for a defined period.
- **Cost per output:** The cost of producing one defined output unit, such as one certified scout.
- **Cost per outcome:** The cost of achieving one unit of measured change, which depends entirely on the strength of the causal design behind the change measure.
- **Cost-effectiveness analysis:** Comparing alternatives by cost per unit of a shared outcome measure.
- **Cost-benefit analysis:** Expressing both costs and outcomes in monetary terms, with all the monetisation risks that entails.

## 3. Core theory

### 1. The four Es, honestly framed

Value for money frameworks commonly organise judgement around economy, efficiency, effectiveness and equity. Economy asks whether inputs were purchased well: did the scout training contract pay a fair price for competent trainers? Efficiency asks how well inputs convert to outputs: what does one certified scout cost? Effectiveness asks whether the outputs produce the intended change, which is where attribution designs from c16 enter. Equity asks how costs and benefits fall across groups: whether female trainees, mobile households or distant conservancies reach the same results. Donors define and weight these differently, and MMT should verify the current framework of each donor at use time rather than assuming one universal rubric.

### 2. Ingredient-based costing and unit costs

Sound cost analysis starts with ingredients, not with totals. For the scout training package, ingredients include trainer fees and travel, venue, per diems, assessment costs, supervision time, and the MEAL effort spent on assessment quality assurance, drawn from the same EUR 168,000 ceiling. Each ingredient gets a quantity, a price and a source note. Shared costs need an allocation rule stated in advance, for example by trainee or by conservancy. The unit cost is then a fraction with two definitions to defend: the numerator, total cost for a stated period and scope, and the denominator, a defined count. Every invented price in this chapter is a PROVISIONAL simulation assumption for teaching arithmetic; in live work, prices come from actual financial records, which is one reason the two donor audits matter.

### 3. Cost per output: the scout certification pipeline

Programme A's Output 1.2 target is 120 scouts scoring at least 80 percent on the field competency test. The scouts_assessments dataset holds 120 unique trainees, and the certification rule is strict: certified only when the species identification score is at least 80 AND attendance is at least 80 percent. In the synthetic data, 63 trainees score below 80, 10 pass the score but fall short on attendance, and 47 trainees are certified. If the training package costs EUR 46,200 (PROVISIONAL simulation assumption), the cost per trainee started is 385.00 and the cost per certified scout is 46,200 divided by 47, which is EUR 982.98. The two figures differ by a factor of more than two, and the correct one for a value for money statement is the cost per certified scout, because the programme buys competence, not attendance. This is also why a certification rule with two conditions changes the denominator and every efficiency claim built on it.

### 4. Cost per outcome: attribution rides along

Cost per outcome divides cost by a measured change, so the causal design rides along inside the ratio. Using the DiD result, treated households gained KES 1,510.69 per year under the parallel trends assumption, with HC1 robust SE KES 233.02 and 95 percent CI KES 1,053.97 to KES 1,967.41. A cost per household of EUR 300 (PROVISIONAL simulation assumption) converts to KES 40,500 at an assumed KES 135 per euro (PROVISIONAL; verify the current rate at use time). Dividing cost by the annual measured gain gives roughly 27 years of measured gain to recover the cost, a striking figure that mostly reveals how much the ratio depends on assumptions: effect duration, income trajectories beyond the study window, indirect benefits such as ecological services, and the credibility of parallel trends. The number is not a verdict on the programme; it is a disciplined way to show which assumptions dominate the claim.

### 5. Cost-effectiveness, cost-benefit and monetisation

Cost-effectiveness analysis compares alternatives on a shared physical outcome, such as cost per certified scout or cost per plot meeting the recovery threshold of bare ground below 20 percent and perennial grass cover at least 35 percent. It avoids monetising human outcomes. Cost-benefit analysis converts outcomes to money and allows a single summary ratio, at the cost of contested valuation choices: what is a year of household income worth, what discount rate applies, whose valuation counts? The chapter's rule is restraint. Monetise only what the evidence base supports, present physical unit costs alongside any monetary ratio, and never let a monetised headline bury the equity question of who produced the gain. A single number that hides its assumptions is worse than several honest numbers.

### 6. Marginal analysis and equity

Average unit costs mislead at the margin. The next 30 certified scouts, taken from the 73 trainees who are not yet certified, will not cost the same as the first 47: the 63 scoring below 80 include trainees who need more coaching, and the 10 who passed the score but missed attendance may be the cheapest to convert, so the marginal cost of the next certificate is likely lower than EUR 982.98 for that group and higher for the hardest cases. Equity enters the same conversation. In the synthetic data, 30 trainees are female and 11 are certified, a rate of about 36.7 percent, while male trainees certify at about 40 percent (36 of 90). Marsabit North certified 26 and Laikipia East 21. A value for money judgement that ignores whether female trainees and remote conservancies face systematically higher costs will quietly recommend excluding them, which is an equity failure dressed as efficiency.

### 7. Honest value for money reporting

A defensible value for money statement in the MMT audit environment has four components: a cost model with sourced or clearly labelled assumptions; an output unit cost with a defended denominator; an outcome measure with its design caveats carried forward, including the sentence that DiD estimates are only as good as the parallel trends assumption; and an equity readout with disaggregation. It also names alternatives: value for money is relational, and EUR 982.98 per certified scout means little without a comparator, such as the cost per certified scout of a residential versus mobile training model (both PROVISIONAL simulation assumptions in this simulation). False precision is the signature failure: a ratio to two decimal places built on unlabelled assumptions invites, rather than survives, audit scrutiny.

## 4. Worked examples

Worked example 1: the scout pipeline. Inputs: training package EUR 46,200 (PROVISIONAL simulation assumption). Denominators: 120 trainees started; certification requires species_identification_score at least 80 AND attendance_pct at least 80; certified count 47. Cost per trainee started: 46,200 divided by 120 equals EUR 385.00. Cost per certified scout: 46,200 divided by 47 equals EUR 982.98. Equity readout: female certification 11 of 30, about 36.7 percent; male certification 36 of 90, 40.0 percent; certified by conservancy, Marsabit North 26, Laikipia East 21. Marginal note: 10 trainees passed the score but failed attendance, likely the cheapest group to certify next, so the marginal cost per additional certificate differs from the average.

Worked example 2: cost per income outcome. Cost per treatment household EUR 300 over the study period (PROVISIONAL simulation assumption); exchange rate KES 135 per euro (PROVISIONAL; verify current rate at use time), giving KES 40,500. Measured annual gain: KES 1,510.69 per household under the parallel trends assumption, SE KES 233.02, CI KES 1,053.97 to 1,967.41. Simple recovery ratio: 40,500 divided by 1,510.69 is about 26.8 years of measured gain. The write-up must state that this ratio assumes the one-year gain persists unchanged, ignores ecological and governance co-benefits, and inherits the DiD assumptions; the estimate is therefore reported as a caveat-bearer, not a verdict, and no claim is made that the programme is or is not worth its cost.

## 5. Diagram

![Accessible conceptual diagram for Economic Evaluation and Value for Money. The visual summarises the value for money build; editable Mermaid source is in curriculum/mastery/diagrams/c18.mmd.](diagrams/c18.svg)

```mermaid
flowchart LR
  I[List ingredients and prices] --> U[Build unit costs]
  U --> O[Cost per output]
  O --> E[Apply effectiveness design]
  E --> C[Cost per outcome]
  C --> Q[Add equity lens]
  Q --> J[Value for money judgement]
  J --> D[Label assumptions and limits]
```

## 6. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Cost per trainee reported as cost per result | Denominator ignores the certification rule. | Use the certified count, 47, as the denominator and defend it. |
| Value for money equated with low MEAL spend | Measurement cost is mistaken for programme performance. | Judge against results: economy, efficiency, effectiveness and equity. |
| Monetised ratio quoted without caveats | Attribution and duration assumptions are hidden. | Carry the DiD assumptions and label every assumption PROVISIONAL or sourced. |
| Efficiency ranking excludes costly groups | Equity is left out of the judgement. | Disaggregate by sex and conservancy before recommending scale-up. |
| Average unit cost used for expansion plans | Marginal costs differ from averages. | Compute marginal cost for the next certificates, including the 10 attendance-fail cases. |
| Currency conversion silently hard-coded | Exchange rates change and audits check them. | State the rate, mark it PROVISIONAL, and verify the current rate at use time. |

## 7. Lab brief

Produce a value for money analysis for the MMT scout certification pipeline and the income outcome. Build an ingredient-based cost model with labelled assumptions, compute cost per trainee started and cost per certified scout using the 47-certified denominator, compute a cost per outcome ratio from the DiD result of KES 1,510.69 with its SE and CI carried forward, disaggregate certification by sex and conservancy, discuss the marginal cost of certifying the next trainees, and finish with a four-E value for money judgement that names its assumptions, comparators and limits.

## 8. Ethics and safeguards

All examples and organisations in this course are fictional. Use synthetic data only. Do not place real beneficiary information, identifiable complaints or safeguarding disclosures in routine MEAL trackers or learning exercises. MEAL staff do not investigate safeguarding allegations. Follow the organisation's authorised, survivor-centred referral pathway and restrict access to authorised personnel. Economic evaluation carries its own ethical risks: efficiency rankings can quietly exclude the most expensive people to reach, monetisation can reduce dignity to a price, and unlabelled assumptions can mislead auditors and donors. Make participation voluntary and accessible. Do not expose people to retaliation through disaggregation or small-cell reporting. Report denominators alongside percentages and explain missing data. Do not claim causality beyond the strength of the design and evidence. Treat community knowledge with respect and agree how it may be documented, stored, interpreted and shared.

## 9. Checkpoint and next step

- [ ] I can explain the chapter concepts without relying on the acronym alone.
- [ ] I can produce the lab artefact and defend its assumptions.
- [ ] I can identify at least one limitation and explain how it affects a decision.
- [ ] I have checked the source links and recorded any version-sensitive requirements.

**Next:** G4. Complete the lab before moving on.

---
id: c07
title: "Quantitative Methods and Sampling"
level: "L1"
hours: 12
prerequisites:
  - c05
outcomes:
  - "Distinguish population, sampling frame and sample and restrict claims to what the frame supports."
  - "Compare probability designs (simple random, systematic, stratified, cluster) with non-probability designs and justify a selection."
  - "Compute indicative sample sizes with stated assumptions for margin of error and design effect, without inventing software outputs."
  - "Explain panel design, attrition and bias risks using the two-round hh_panel frame of 400 households."
verified_on: "2026-12-05"
sources:
  - "https://www.wfp.org/publications/consolidated-approach-reporting-indicators-food-security-cari"
  - "https://www.oecd.org/en/publications/development-co-operation-tips-tools-insights-practices_be69e0cf-en/managing-for-sustainable-development-results_8e326a5d-en.html"
  - "https://www.unevaluation.org/2016-Norms-and-Standards"
datasets_used:
  - hh_panel
gate: null
---

# C07: Quantitative Methods and Sampling

## 1. Why this matters (MMT scenario)

Programme A's household evidence rests on numbers: income in KES, food consumption scores, the share of members reporting transparent revenue distribution moving from 34% to 75%. Those numbers are only as good as the way households were selected. Measure the roadside settlements because they are easy to reach, and the sample quietly excludes the mobile pastoralist households the programme most needs to understand. Measure income in a lean season at baseline and a harvest season at endline, and the "change" is mostly weather. The simulation panel hh_panel.csv carries 400 households over two rounds, 200 per treatment x round cell, and produces a recomputed difference-in-differences of KES 1,510.69. Whether that number deserves a management decision depends on the frame, the design, the precision and the bias risks covered in this chapter.

## 2. Definitions

- **Population:** Every unit about which the programme wants to make a statement, such as member households of Programme A conservancies.
- **Sampling frame:** The concrete list or set from which the sample is actually drawn, which may cover the population imperfectly.
- **Probability sample:** A sample in which every unit's chance of selection is known and non-zero.
- **Simple random sampling:** Selection purely by chance from the whole frame, giving each unit an equal probability.
- **Systematic sampling:** Selection at a fixed interval, such as every tenth household on a list, after a random start.
- **Stratified sampling:** Dividing the frame into strata, such as county, sampling each separately, and combining the results.
- **Cluster sampling:** Sampling groups, such as settlements, first and then units within them, trading precision for logistics.
- **Non-probability sample:** A sample built on judgement or availability, such as purposive or convenience selection, which cannot support population percentage claims.
- **Design effect:** The factor by which a design, usually clustering, inflates variance compared with simple random sampling of the same size.
- **Margin of error:** The half-width of the confidence interval for an estimate, often reported as plus or minus percentage points.
- **Panel survey:** Repeated measurement of the same units across rounds, as in the two-round household panel.
- **Attrition:** The loss of panel units between rounds, which can bias change estimates if leavers differ from stayers.

## 3. Core theory

### 1. Population, frame and sample

Design starts by naming the population: for the household stream it is member households of the Programme A conservancies in Marsabit and Laikipia. The frame is the operational list you can actually sample from. In the simulation, hh_panel.csv is that frame: 400 stable household identifiers, T0000 to T0199 for treatment and C1000 to C1199 for comparison, each observed at baseline and endline, 200 households per treatment x round cell, split evenly between Marsabit and Laikipia. Frames carry coverage error: a conservancy membership list may omit households without fixed dwellings, newcomers and women headed households registered under a male relative. State who the frame includes and excludes, and claim results only for the frame, not an imagined wider population.

### 2. Probability designs and when each fits

With a full frame, four probability designs are available. Simple random sampling is the reference for precision formulas, but it scatters fieldwork. Systematic sampling is quicker in the field: take every k-th household after a random start, first checking that the list has no repeating pattern the interval could mirror. Stratified sampling divides the frame, for example by county, conservancy or household head sex, samples each stratum, and guarantees that smaller groups are represented; it usually improves precision when strata differ. Cluster sampling selects settlements first and households within them: with 40 percent of target areas having unreliable connectivity, clusters cut travel and follow-up costs, but households in the same settlement resemble each other, which widens intervals through the design effect.

### 3. Non-probability designs and their limits

Purposive, convenience and snowball samples select on judgement or availability. They are the right tools for depth: focus group discussions, key informant interviews and pretesting in c08 deliberately seek information-rich cases, not representativeness. The error is statistical cross-dressing: reporting a percentage from a convenience sample as if it described the population, for example a county-wide figure for members reporting transparent revenue distribution. The logframe's outcome and impact percentages, 22% to 55% of monitored plots and 34% to 75% of members, must rest on probability-based measurement with a documented frame and design, and any non-probability evidence must be labelled as indicative only.

### 4. Sample size intuition, precision and the design effect

For a proportion near 50 percent at 95 percent confidence, the margin of error is about 1.96 times the square root of 0.25 divided by n. At n = 400 that is about 4.9 percentage points. Precision improves only with the square root of n: four times the sample buys roughly half the margin. Clustering worsens it: the design effect is 1 + (m - 1) x ICC, where m is the average cluster take and ICC the intra-cluster correlation, and the effective sample size is n divided by the design effect. With a design effect of 1.5, 400 households behave like about 267, and the margin widens to about 6.0 points. These are illustrative conventions, not software outputs; a real design states its assumptions, and analyses must respect sampling weights where they apply.

### 5. Panels and attrition

The hh_panel file is a panel: the same 400 households at two rounds, 800 rows in total. Panels measure change inside households, which supports the difference-in-differences estimate in c11 and c16, and detect change with fewer rounds than repeated cross-sections. Their weakness is attrition. Households move, split or withdraw, and if departure relates to the outcome, the surviving panel drifts away from the population. Mitigation is procedural: record contact details and tracking consent at baseline, document the reason for every departure, compare leavers with stayers on baseline characteristics, and report the round-to-round retention rate alongside every change estimate.

### 6. Bias risks in MMT field conditions

Selection bias enters when access drives the sample: roadside settlements, households with phones, cooperators who like the programme. Non-response bias enters when the absent are systematically different: mobile herders following seasonal pasture are hardest to find precisely when their income patterns matter most. Seasonal timing distorts income_kes, which in pastoral livelihoods moves with rain and livestock sales, so both rounds must sit in comparable seasons. Enumerators can influence answers, and respondents may shade income or consumption toward what they think secures assistance. The defence is design plus documentation: state the risks in the plan, monitor response rates by stratum during fieldwork, and record every deviation.

### 7. Power as a concept

Power is the probability that a design detects an effect of a stated size if that effect exists. It rises with sample size and with larger true effects, and falls with clustering and attrition. Reason about power without inventing software outputs for this course. The synthetic panel makes the intuition concrete: the recomputed difference-in-differences of KES 1,510.69 sits far from zero relative to its HC1 standard error of KES 233.02, roughly six and a half standard errors, so a difference of this size is easy to detect at this sample size. A programme that cares about smaller differences, or faces high variance and clustering, needs a larger sample, and that reasoning belongs in the design, not in the report.

## 4. Worked examples

Worked example 1: reading the panel and recomputing the estimate. hh_panel.csv has 400 households x 2 rounds = 800 rows. Mean income_kes by cell: treatment baseline KES 8,144.34, treatment endline KES 9,965.52, comparison baseline KES 8,317.77, comparison endline KES 8,628.27. The change is +KES 1,821.18 for treatment and +KES 310.50 for comparison; subtracting the comparison trend from the treatment trend gives a difference-in-differences of about KES 1,511, and the recomputed value from unrounded data is KES 1,510.69, with HC1 robust SE KES 233.02 and a 95 percent confidence interval of KES 1,053.97 to 1,967.41. Hand subtraction of rounded means can differ from the recomputed value by a rounding unit, a small but useful lesson in precision. Interpretation stays inside the design: treatment households' income rose about KES 1,511 more than comparison households' did, and the causal reading is c16's business.

Worked example 2: precision arithmetic with a design effect. MMT wants county-level percentages from 400 households split 200 Marsabit and 200 Laikipia. For a proportion near 50 percent, the simple-random margin at 95 percent confidence is about 1.96 x sqrt(0.25/400) = about 4.9 percentage points, while a county stratum of 200 gives about 6.9 points. If fieldwork is clustered with a design effect of 1.5, the effective sample size falls to about 267 for the pooled 400, widening the pooled margin to about 6.0 points. The design choice is therefore explicit: clusters save the connectivity budget, strata protect county representation, and every saving is paid for in precision, which is reported rather than hidden.

Worked example 3: stratified allocation. If the member population is roughly 70 percent Marsabit and 30 percent Laikipia, proportional allocation of 400 households gives about 280 and 120; equal allocation gives 200 and 200 with equally precise county estimates but needs weighting back when results are pooled. The plan must state its choice, and the analysis must follow it.

## 5. Diagram

![Accessible conceptual diagram for Quantitative Methods and Sampling. The visual summarises the chapter framework; editable Mermaid source is in curriculum/mastery/diagrams/c07.mmd.](diagrams/c07.svg)

```mermaid
flowchart LR
  P[Target population] --> F[Sampling frame]
  F --> D[Choose design]
  D --> S[Draw sample]
  S --> R1[Round 1 baseline]
  R1 --> R2[Round 2 endline]
  R2 --> E[Estimate with precision]
  E --> C[Bias and power checks]
  C --> O[Report with limits]
  A[Attrition and bias] -. threatens .-> R2
  W[Design effect and weights] -. adjust .-> E
```

## 6. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Percentage claims from a convenience sample | Non-probability selection was used for a population estimate. | Reserve percentages for probability designs and label indicative evidence. |
| The frame does not match the claim | Mobile or unlisted households are missing from the list. | Document frame coverage and restrict claims to the framed population. |
| Change looks dramatic but is seasonal | The rounds sat in different livelihoods seasons. | Schedule comparable seasons for both rounds and record the timing. |
| Attrition is silent in the report | Leavers were dropped without documentation. | Track, document and compare leavers with stayers, and report retention. |
| Precision is quoted ignoring clustering | The margin was computed as if simple random. | Apply and report the design effect and the effective sample size. |
| Sample size is decided by budget habit | No precision or power reasoning was recorded. | State assumptions, compute indicative margins and justify the trade-off. |

## 7. Lab brief

Design the sampling plan for an endline round of the MMT household panel. Define the target population and the sampling frame, choose and justify a probability design, compute an indicative sample size with stated assumptions for margin of error and design effect, allocate the sample across county strata and treatment arms, and write an attrition and bias mitigation plan. Test computability on the hh_panel simulation file (400 households, two rounds, columns household_id, treatment, endline, county, household_head_sex, income_kes) by reproducing the cell means and the recomputed difference-in-differences of KES 1,510.69, and present the estimate with its limitations.

## 8. Ethics and safeguards

All examples and organisations in this course are fictional. Use synthetic data only. Sampling is an ethical act: who is included decides who is served, so designs must reach mobile households, women headed households and remote clusters rather than the nearest road. Participation requires informed consent, a clear statement of burden and a voluntary withdrawal route; household identifiers such as household_id stay inside the analysis file and never appear in published outputs. Report disaggregated results with denominators and minimum cell sizes so small groups are visible without being exposed. Seasonal timing and enumerator behaviour affect what people say, so train teams, document deviations and never press respondents for answers they cannot give. Do not claim causality beyond the strength of the design; the panel estimate is evidence, not proof.

## 9. Checkpoint and next step

- [ ] I can distinguish population, frame and sample and defend each choice.
- [ ] I can produce the lab artefact and defend its assumptions.
- [ ] I can identify at least one limitation and explain how it affects a decision.
- [ ] I have checked the source links and recorded any version-sensitive requirements.

**Next:** c08. Complete the lab before moving on.

---
id: c11
title: "Quantitative Analysis"
level: "L2"
hours: 12
prerequisites:
  - c07
  - c10
outcomes:
  - "Clean and validate a two-round panel dataset and document every correction in a reproducible log."
  - "Compute and interpret descriptive statistics by treatment arm and round, including counts, means, spread, outliers and missing data."
  - "Compute a difference-in-differences estimate and report it with a robust standard error and a 95 percent confidence interval."
  - "State the assumptions and limits of the design and write an interpretation that does not overclaim causality."
verified_on: "2026-12-05"
sources:
  - "https://www.oecd.org/en/publications/development-co-operation-tips-tools-insights-practices_be69e0cf-en/managing-for-sustainable-development-results_8e326a5d-en.html"
  - "https://www.unevaluation.org/2016-Norms-and-Standards"
  - "https://www.odpc.go.ke/"
  - "https://www.oecd.org/dac/effectiveness/45827300.pdf"
datasets_used:
  - hh_panel
gate: null
---

# C11: Quantitative Analysis

## 1. Why this matters (MMT scenario)

MMT's Programme A team has just closed the second round of the 400-household panel survey. The grant manager wants to know whether the grazing-plan package changed household income, and the MEAL Officer is holding a file with 800 rows: 200 treatment and 200 comparison households, each observed at baseline and endline, with income recorded in KES. Without a disciplined analysis routine, three failures are likely. The team reports only endline averages and attributes the whole gap to the programme. A helpful assistant deletes rows with strange values, and no record of the deletion survives. Or the number travels to a county meeting without any statement of uncertainty, and the audience treats a fragile estimate as a fact. This chapter builds the routine that prevents those failures: clean and document, describe before you estimate, estimate with uncertainty, and interpret within the limits of the design.

## 2. Definitions

- **Data cleaning:** Documented corrections that make a dataset internally consistent, such as resolving duplicates, impossible values and inconsistent labels.
- **Validation check:** A rule the dataset must satisfy, for example that every household appears exactly once per round and income is never negative.
- **Descriptive statistic:** A summary such as a mean, median or proportion that describes the observed data without carrying a causal claim.
- **Dispersion:** How spread out values are, commonly summarised with a standard deviation or percentiles.
- **Outlier:** A value far from the rest of the distribution that may be an error, an extreme but real case, or both; it is investigated, not automatically deleted.
- **Missing data:** Values never collected or lost in processing; they are counted and reported, never silently filled.
- **Difference-in-differences (DiD):** An estimate that compares the change in an outcome between treatment and comparison groups, so that changes common to both groups cancel out.
- **Standard error:** The estimated uncertainty of a statistic across repeated samples; smaller standard errors mean more precise estimates.
- **Robust (HC1) standard error:** A standard error calculated so that unequal variance between groups does not make the reported precision misleading.
- **95 percent confidence interval:** A range that would cover the true value in about 95 of 100 repeated samples; it communicates precision, not certainty about any single result.
- **Analysis plan:** A short document that fixes questions, variables, comparisons and decision rules before results are seen.
- **Reproducible log:** The documented sequence of steps and corrections that lets a reviewer re-run the analysis from the raw file to the final number.

## 3. Core theory

### 1. Analysis starts with questions and a plan

An estimate is only useful if it answers a named question connected to a decision. Before touching data, write an analysis plan: the question, the variables, the comparison, the rules for excluding records, and the products the analysis will feed. For MMT, the question is whether the grazing-plan package changed household income between rounds, and the decision is whether the county teams extend the package in the next season. Fixing the rules in advance protects the team from quietly searching for a combination that looks good. The plan also records who runs the analysis, who reviews it and where the results will be discussed. This is the same discipline the evaluation norms call credibility: the analysis can be traced, challenged and repeated.

### 2. Clean and validate before you estimate

Cleaning is not a preliminary chore; it is part of the evidence. Start with structural checks: does every household appear once per round, do the identifiers match across rounds, and do the group sizes match the design? For hh_panel the expected structure is 800 rows covering 400 households, two rounds, and 200 households per treatment by round cell. Then check values: income_kes must be a non-negative number, the round labels must be consistent, and the county and household_head_sex categories must use one spelling each. Every correction goes into a cleaning log that records the rule, the number of rows affected, the action taken and the date. A correction that cannot be reproduced from the raw file is not a correction; it is an edit nobody can audit.

### 3. Describe before you model

Descriptive statistics are the first analytical product, not a skipped formality. They reveal the shape of the data, the size of the raw gap between arms, impossible values and imbalance between groups. Report counts with every mean, because a mean of 200 households and a mean of 23 surviving rows are different kinds of evidence. Report dispersion, because two arms with similar means but very different spread tell different stories. At MMT this discipline pays for itself: the descriptive table by treatment arm and round is the table county staff can read, and it is the table that makes the later estimate believable.

### 4. The difference-in-differences logic

A before-and-after comparison inside one group confuses programme effects with everything else that changed between rounds: rains, prices, a new market road. The DiD logic uses the comparison group to net out changes common to both arms. Compute the change in the treatment arm, compute the change in the comparison arm, and subtract. The result estimates the additional change associated with the programme, under the assumption that, without the programme, both arms would have moved in parallel. That parallel-trends assumption is the load-bearing wall of the interpretation. It cannot be proved from the outcome variable alone; it is supported by arguing about the two groups' comparability, checking balance at baseline and being honest about anything that hit one arm and not the other, such as a shock localised to one county.

### 5. Uncertainty: robust standard errors and intervals

A point estimate without uncertainty invites over-reading. The standard error describes how much the estimate would move between repeated samples; the 95 percent confidence interval is roughly the estimate plus and minus about 1.96 standard errors. Robust HC1 standard errors are used when the two arms may have different variance, which is common in income data. The interval does two jobs for MMT: it shows management how precise the estimate is, and it shows whether values that would change the decision are compatible with the data. If the interval spans amounts that would and would not justify scaling up, the honest message is that the evidence is informative but not yet decisive.

### 6. Interpret within the limits of the design

The hh_panel design supports a specific claim: under the parallel-trends assumption, the average income change associated with the package in the study window, for the households studied. It does not support claims about every household, about indicators the panel never measured, or about effects in conservancies outside the study. Interpretation should name the assumption, name the window, name the population, and state what would change the conclusion. If the interval had included zero, the correct sentence would be that the data cannot distinguish the effect from no effect, not that the programme did nothing. Reporting the estimate, its uncertainty and its limits together is what separates an analysis pack from a talking point.

## 4. Worked examples

**Example 1: the hh_panel DiD walkthrough.** The analysis file holds 800 rows for 400 households, with 200 households in each treatment by round cell. The descriptive table shows mean income_kes of KES 8,144.34 for the treatment arm at baseline and KES 9,965.52 at endline, a change of KES 1,821.19. The comparison arm moves from KES 8,317.77 to KES 8,628.27, a change of KES 310.50. The DiD estimate is 1,821.19 minus 310.50, which is KES 1,510.69. It is reported with an HC1 robust standard error of KES 233.02 and a 95 percent confidence interval of KES 1,053.97 to KES 1,967.41, which is the estimate plus and minus about 1.96 times 233.02. The interval excludes zero, so the data are more consistent with a positive effect than with none, under the parallel-trends assumption. The memo states the population (400 panel households), the window (two rounds) and the assumption, and does not claim the package lifted every household by KES 1,510.69.

**Example 2: validation before the estimate.** Before any model, the team runs the structural checks. The file must contain exactly 800 rows; every household_id must appear exactly twice, once at endline 0 and once at endline 1; the treatment and comparison cells must each hold 200 rows at each round; income_kes must be non-negative. The county field takes only Marsabit and Laikipia, and household_head_sex takes only the agreed categories, which exists precisely so that disaggregation practice is possible. Any failed check produces a log entry, not a silent fix. The descriptive table is checked for dispersion too: cell standard deviations sit around KES 1,532 to KES 1,751 in these data, which is the spread that makes the arm-level means sensible to compare. Had a cell contained 187 rows instead of 200, the analysis would stop until the gap was explained and documented.

## 5. Diagram

![Accessible conceptual diagram for Quantitative Analysis. The visual summarises the analysis pipeline from raw data to interpreted memo; editable Mermaid source is in curriculum/mastery/diagrams/c11.mmd.](diagrams/c11.svg)

```mermaid
flowchart LR
  A[Raw hh_panel export] --> B[Validation checks]
  B --> C[Clean analysis file]
  C --> D[Descriptive statistics]
  D --> E[Means by arm and round]
  E --> F[DiD estimate]
  F --> G[SE and confidence interval]
  G --> H[Interpretation and limits]
  H --> I[Analysis memo]
  X[Outliers and missing data] -. document .-> C
  Q[Analysis questions] -. guide .-> D
```

## 6. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Report shows only the endline gap between arms | Baseline imbalance is mistaken for programme effect. | Report the double change: the DiD compares changes, not levels. |
| Rows disappear and nobody can say why | Corrections were made by hand with no log. | Keep a reproducible cleaning log with rule, count, action and date. |
| Estimate quoted without SE or interval | Uncertainty treated as optional decoration. | Report the HC1 SE and the 95 percent CI beside every estimate. |
| Interval read as a 95 percent probability for this study | The frequentist interval is misinterpreted. | Explain it covers the true value in about 95 of 100 repeated samples. |
| "The programme raised every household's income by KES 1,510.69" | An average effect is read as a uniform effect. | State the average, the population and the assumption in one sentence. |
| Percentages reported without denominators | Missing and excluded rows are invisible. | Report counts beside every percentage and explain missing data. |

## 7. Lab brief

Build an hh_panel analysis pack for the 400-household panel. Include a validation and cleaning log; a descriptive table of income_kes by treatment arm and round with counts, means and spread; the difference-in-differences estimate with the HC1 robust standard error of KES 233.02 and the 95 percent confidence interval of KES 1,053.97 to KES 1,967.41; and a half-page limitations memo that names the parallel-trends assumption, plausible confounders such as season and prices, and what the design cannot answer. Every correction must be reproducible from the raw file to the final result, and every percentage must carry its denominator.

## 8. Ethics and safeguards

All examples and organisations in this course are fictional. Use synthetic data only. Analysis files must be de-identified before they leave the secure storage environment described in c10, and data protection obligations under the Kenya Data Protection Act 2019 (UNVERIFIED: verify current requirements at use time with the ODPC) apply to any real analysis you later conduct. Do not delete or edit records without a log; a tidy dataset that hides its corrections is a dishonest dataset. Report denominators, missing data and exclusions so readers can see what the numbers rest on. Disaggregate only when cell sizes protect people from re-identification, especially in small conservancy populations. Do not expose households to harm by publishing locations or small-cell results. Do not claim causality beyond the strength of the design, and never present an estimate as more certain than its interval allows.

## 9. Checkpoint and next step

- [ ] I can clean and validate a panel dataset and document every correction reproducibly.
- [ ] I can compute and interpret descriptives, a DiD estimate, a robust SE and a 95 percent CI.
- [ ] I can state the parallel-trends assumption and the limits of what the design supports.
- [ ] I have checked the source links and recorded any version-sensitive requirements.

**Next:** c12. Complete the lab before moving on.

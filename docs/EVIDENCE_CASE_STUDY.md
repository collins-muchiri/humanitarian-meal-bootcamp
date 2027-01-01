# Humanitarian MEAL: from raw submissions to accountable indicators

**Research case study | 1 January 2027 | Muchiri Collins Kamama**

**Evidence status:** Executed read-only analysis of committed synthetic Project TUMAINI training datasets. Independent portfolio work; no institutional endorsement or measured client benefit is implied.

## Research question

How does deduplicating submissions and defining the correct household-level denominator change an assistance-reporting indicator?

## Problem and significance

Programme teams may confuse submissions with unique households, count duplicate surveys and overstate service reach. A traceable analysis copy protects the raw record while improving reporting.

## Methodology and comparison

Read the committed raw and reference PDM CSVs and baseline register. Compare distinct submission IDs, assert duplicates are exact, verify the reference retains one row per submission, join assisted unique household IDs to baseline and restrict the denominator to known displacement status. Produce aggregate counts only.

## Architecture and design decisions

Synthetic baseline register and Kobo-style PDM export -> immutable raw CSV -> DQA decisions and reference copy -> household-level join -> indicator -> decision brief and action tracker. The course includes logframe, data-quality review, feedback, evaluation and learning exercises.

## Reproducible experiment

Clone this repository, check out the commit containing this case study, use a clean Python 3.10+ environment, and run from the repository root. Python 3.11/3.12 or later compatible dependencies are recommended; the local SDG run used pandas 2.2.3 and the DQ run used openpyxl 3.1.5. All data used here are fictional. 

```bash
python docs/evidence_experiment.py
```

See [experiment source](evidence_experiment.py). Capture the output, dependency versions and commit SHA. Compare the JSON values with the baseline below; differences require investigation, not silent updating.

## Results and interpretation

123 raw submissions became 120 unique submissions (3 exact duplicate rows). Of 81 unique households reporting assistance, all matched the baseline and 43 were recorded displaced (43/81 = 53.09%). This is a descriptive synthetic exercise; it does not imply representativeness or programme impact.

Observed output, executed locally on 1 January 2027:

```json
{
  "assisted_unique_households": 81,
  "displaced_numerator": 43,
  "displaced_pct": 53.09,
  "duplicate_rows": 3,
  "known_displacement_denominator": 81,
  "raw_rows": 123,
  "reference_rows": 120,
  "unique_submissions": 120,
  "unmatched_assisted_households": 0
}
```

## Limitations and ethical boundaries

The reference extract retains unresolved fields and is not ground truth. The unit is household, not submission. The baseline status may not match current status. No sampling weights, real-world coverage inference or causal attribution are justified; no real beneficiaries are represented.

## Improvement tracking

Track unresolved fields, disaggregation gaps and feedback response times in the existing action tracker. Test the analysis with inconsistent duplicates and unmatched IDs, compare two independent reviewers, and measure each stage against a pre-agreed reporting checklist.

| ID | Indicator | Baseline (2027-01-01) | Proposed acceptance target | Next action |
|---|---|---|---|---|
| MEAL-01 | Exact duplicate rows | 3 raw; 0 reference | 0 in analysis copy; raw preserved | Repeat on each synthetic export |
| MEAL-02 | Unmatched assisted households | 0 of 81 | Report all unmatched, investigate before release | Add unmatched fixture |
| MEAL-03 | Feedback response within agreed SLA | Not measured | Set with programme team | Track response and closure timestamps |

Maintain an evidence register for each change: issue ID, hypothesis, input fixture/version, commit SHA, baseline, proposed target, observed retest, delta, pass/fail, reviewer, evidence link, date and next decision. For missing baselines record “not measured,” never zero. Keep the baseline fixed until the change is assessed. Review each release and after an approved pilot; do not present targets as achieved outcomes.

## References and traceability

- [Dataset guide](../tools/data/README_DATASETS.md)
- [Worked examples](../curriculum/WORKED_EXAMPLES.md)
- [WHO data quality desk review](https://www.who.int/publications/i/item/9789240047389)
- [Repository README](../README.md)

The experiment is deliberately small and free to run. A reproducible synthetic result demonstrates a specific technical property, not an independently audited operational outcome.

# Lab C18: Value for Money Analysis

## Purpose

Produce a value for money analysis for the MMT scout certification pipeline and the income outcome. Build an ingredient-based cost model with labelled assumptions, compute cost per trainee started and cost per certified scout using the 47-certified denominator, compute a cost per outcome ratio from the DiD result of KES 1,510.69 with its SE and CI carried forward, disaggregate certification by sex and conservancy, discuss the marginal cost of certifying the next trainees, and finish with a four-E value for money judgement that names its assumptions, comparators and limits.

## Materials

- tools/data/mmt/scouts_assessments.csv and tools/data/mmt/hh_panel.csv with their data dictionaries (fully synthetic training data).
- The c18 notes and the c16 DiD canonical figures.
- Spreadsheet tool.
- No real beneficiary data.

## Steps

1. List the ingredients of the scout training package with quantity, price and source note; mark every invented price as a PROVISIONAL simulation assumption.
2. State the certification rule (score at least 80 AND attendance at least 80 percent), count certified trainees from the dataset, and confirm the count is 47.
3. Compute cost per trainee started (120 denominator) and cost per certified scout (47 denominator); explain in one sentence which belongs in a value for money statement and why.
4. Compute the cost per outcome ratio: convert an assumed cost per household to KES at an assumed, labelled exchange rate, then divide by the DiD gain of KES 1,510.69, carrying the SE KES 233.02 and CI KES 1,053.97 to 1,967.41 forward into the write-up.
5. Disaggregate certification by sex and conservancy, and write three sentences on what the differences imply for the equity E.
6. Discuss marginal cost: what certifying the 10 score-pass, attendance-fail trainees would likely require versus the 63 who scored below 80.
7. Write the four-E judgement with named assumptions, at least one named comparator, and explicit limits on any causal or monetised claim.

## Acceptance criteria

- All arithmetic is correct and each denominator is defended.
- Every invented price and rate is labelled PROVISIONAL simulation assumption.
- The DiD caveats travel with the cost per outcome figure.
- Equity disaggregation by sex and conservancy is present and interpreted.
- The judgement addresses economy, efficiency, effectiveness and equity, not efficiency alone.
- False precision is avoided: rounding and assumption labels are visible.

## Reset steps

1. Open a blank workbook and recreate the ingredient table from scratch.
2. Remove previous calculations and keep only the dataset paths and canonical figures.
3. Recompute every ratio from raw counts rather than editing the old sheet.
4. Compare the new analysis against the acceptance criteria.

## Submission

Submit the cost model and value for money analysis, a 150-250 word rationale explaining your denominators, assumptions and equity findings, and a short list of unresolved questions.

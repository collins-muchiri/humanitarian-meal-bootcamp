# Lab C11: Quantitative Analysis

## Purpose

Build an hh_panel analysis pack for the 400-household panel. Include a validation and cleaning log; a descriptive table of income_kes by treatment arm and round with counts, means and spread; the difference-in-differences estimate with the HC1 robust standard error of KES 233.02 and the 95 percent confidence interval of KES 1,053.97 to KES 1,967.41; and a half-page limitations memo that names the parallel-trends assumption, plausible confounders such as season and prices, and what the design cannot answer. Every correction must be reproducible from the raw file to the final result, and every percentage must carry its denominator.

## Materials

- The hh_panel data dictionary and the c11 chapter notes.
- Spreadsheet or analysis tool of your choice; describe methods conceptually, do not invent software outputs.
- The MMT simulation profile and c10 storage and protection rules.
- No real beneficiary data.

## Steps

1. Write a five-line analysis plan: question, comparison, exclusion rules, products and review forum.
2. Run structural validation on the panel: 800 rows, 400 households, one row per household per round, 200 rows per treatment by round cell, non-negative income_kes, single-spelling category labels.
3. Log every correction with rule, row count, action, date and author; leave unexplained failures unresolved and flagged rather than silently fixed.
4. Produce the descriptive table of income_kes by treatment arm and round with counts, means and dispersion, and check it against the expected cell sizes.
5. Compute the change in each arm, the difference-in-differences estimate, and report it with the HC1 robust standard error of KES 233.02 and the 95 percent confidence interval of KES 1,053.97 to KES 1,967.41.
6. Write the half-page limitations memo: parallel trends, season and price confounders, population and window, and what the design cannot answer.
7. Ask a peer to re-run your documented steps from the raw file and confirm they reach the same numbers.

## Acceptance criteria

- The cleaning log reproduces every correction from raw data to final result.
- The descriptive table carries counts beside every mean and dispersion beside every arm.
- The DiD estimate, SE and interval match the canonical values exactly.
- The limitations memo names the parallel-trends assumption and at least two confounders.
- No percentage is reported without its denominator.
- No causal claim exceeds what the two-round, two-arm design supports.

## Reset steps

1. Reload the raw hh_panel file; do not reuse a corrected copy.
2. Keep only the analysis plan; discard previous corrections and results.
3. Rebuild the log, table and estimate from the documented steps, not by editing the previous answer.
4. Compare your new version with the acceptance criteria.

## Submission

Submit the analysis pack, a 150-250 word rationale explaining the cleaning decisions and how you worded the causal claim, and a short list of unresolved questions.

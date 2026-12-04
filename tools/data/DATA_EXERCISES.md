# Data Exercises

All exercises use fictional Project TUMAINI records. Preserve original files and work on copies.

## Exercise 1: Baseline profile

Summarise `household_baseline.csv`. Confirm the 180 records and 60 records per community. Document the unit of analysis, fields, missing values, category consistency and limitations.

## Exercise 2: Post-distribution monitoring quality

Profile `post_distribution_monitoring_raw.csv`. Confirm 123 raw rows and 120 unique submission IDs. Find the three exact duplicate pairs. Detect the invalid date, implausible household size, missing responses and community label variation. Do not change the source export.

## Exercise 3: Review the analysis copy and cleaning log

Compare `post_distribution_monitoring_reference.csv` with the raw export and read `post_distribution_monitoring_dqa_log.csv` plus [PDM DQA notes](POST_DISTRIBUTION_MONITORING_DQA_NOTES.md).

Explain:
- Why one exact duplicate row can be removed from an analysis copy.
- Why household size 99 is only provisionally corrected after checking the baseline and still requires field verification.
- Why the River Bend label can be normalised for analysis but household movement must still be checked.
- Why the invalid date remains blank.
- Why a blank satisfaction answer and a blank awareness answer must not be imputed.

## Exercise 4: Indicator analysis

Join PDM to baseline using household ID. Define whether the unit is a submission or a unique household. Calculate the displaced-household sample profile only after duplicate review and community consistency checks. Explain why this does not estimate coverage of the full 600-household caseload.

## Exercise 5: Satisfaction analysis

Use the reference analysis copy. Include records where assistance was received and satisfaction is a substantive response. State the valid n, show category counts and denominators, and report limitations. Do not infer a cause for differences between communities.

## Exercise 6: Field monitoring

Summarise `field_monitoring_visits.csv` by community, activity and completion status. The file has 90 records: 28 completed, 26 completed with limitations and 36 not completed. Identify the 44 records where action is required.

## Exercise 7: Community feedback

Use `community_feedback_log.csv` to classify trends and response status. The file has 65 records: 37 closed, 14 referred through the approved pathway, 8 in progress and 6 pending response. Keep referrals separate from closures and do not infer sensitive case categories from a generic referral status.

## Deliverables

Submit a reproducible cleaning log, data dictionary, data quality assessment, descriptive analysis and short management interpretation note. Each calculation must state its source, unit, denominator and limitations.

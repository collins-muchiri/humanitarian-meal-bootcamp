# hh_panel data quality assurance note

**Status:** synthetic teaching data. The checks below are design checks, not independent validation of a real data collection process.

Expected design checks: 800 rows; 400 unique households; exactly two rounds per household; 200 households in each arm; treatment and comparison both represented in baseline and endline. With the committed seed and model, the recomputed difference-in-differences interaction is KES 1,510.69, HC1 robust standard error KES 233.02 and 95 percent confidence interval [KES 1,053.97, KES 1,967.41]. Recompute these values from the CSV before interpreting them. This is a synthetic demonstration, not an impact claim about a real programme. Income values are rounded to whole KES after generation.

## Minimum review log

| Check | Result | Reviewer action |
|---|---|---|
| Row count and expected grain | To be recomputed by learner | Record the observed result and date |
| Duplicate keys | To be recomputed by learner | List keys and disposition |
| Missingness and range checks | To be recomputed by learner | Keep missing distinct from zero |
| Denominators and definitions | To be recomputed by learner | State numerator, denominator and exclusions |

Do not silently overwrite raw files. Keep any cleaned analysis copy and change log separate.

# plots_transects data quality assurance note

**Status:** synthetic teaching data. The checks below are design checks, not independent validation of a real data collection process.

Expected design checks: 96 unique plot IDs and 192 rows, with two seasons per plot. Check coordinate ranges, duplicate plot-season combinations, percentage bounds, rainfall units and the 100-point transect denominator. Seasonal differences are synthetic and are not evidence of actual ecological recovery. Do not interpret a GPS coordinate as a real field location.

## Minimum review log

| Check | Result | Reviewer action |
|---|---|---|
| Row count and expected grain | To be recomputed by learner | Record the observed result and date |
| Duplicate keys | To be recomputed by learner | List keys and disposition |
| Missingness and range checks | To be recomputed by learner | Keep missing distinct from zero |
| Denominators and definitions | To be recomputed by learner | State numerator, denominator and exclusions |

Do not silently overwrite raw files. Keep any cleaned analysis copy and change log separate.

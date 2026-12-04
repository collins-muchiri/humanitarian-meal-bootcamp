# wash_sensors data quality assurance note

**Status:** synthetic teaching data. The checks below are design checks, not independent validation of a real data collection process.

Expected design checks: 14 boreholes x 90 daily records = 1,260 rows, unique borehole-date pairs, non-negative yield and downtime between 0 and 24 hours. The 90-day window is a simulation assumption, not specified in the curriculum source. Check missing days, sensor drift and whether a quality flag is a measurement or a verified water safety result. These records are synthetic and must not guide real water safety decisions.

## Minimum review log

| Check | Result | Reviewer action |
|---|---|---|
| Row count and expected grain | To be recomputed by learner | Record the observed result and date |
| Duplicate keys | To be recomputed by learner | List keys and disposition |
| Missingness and range checks | To be recomputed by learner | Keep missing distinct from zero |
| Denominators and definitions | To be recomputed by learner | State numerator, denominator and exclusions |

Do not silently overwrite raw files. Keep any cleaned analysis copy and change log separate.

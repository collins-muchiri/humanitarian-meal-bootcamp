# cfm_log data quality assurance note

**Status:** synthetic teaching data. The checks below are design checks, not independent validation of a real data collection process.

Expected design checks: 340 records with unique record IDs and dates in the 2026 simulation period. Category 5 is always status=referred and has no closed date. A referral is a safe hand-off, not proof that the concern was resolved. Exclude restricted case narratives from routine analysis. The category 5 message text is deliberately withheld. Count closure using status=closed, not a nonblank referral date or any broad 'resolved' recode.

## Minimum review log

| Check | Result | Reviewer action |
|---|---|---|
| Row count and expected grain | To be recomputed by learner | Record the observed result and date |
| Duplicate keys | To be recomputed by learner | List keys and disposition |
| Missingness and range checks | To be recomputed by learner | Keep missing distinct from zero |
| Denominators and definitions | To be recomputed by learner | State numerator, denominator and exclusions |

Do not silently overwrite raw files. Keep any cleaned analysis copy and change log separate.

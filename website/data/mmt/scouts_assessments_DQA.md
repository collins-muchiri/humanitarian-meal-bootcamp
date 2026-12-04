# scouts_assessments data quality assurance note

**Status:** synthetic teaching data. The checks below are design checks, not independent validation of a real data collection process.

Expected design checks: 120 unique trainee IDs, score and attendance between 0 and 100, and certification consistent with the stated rule (score >=80 and attendance >=80). Report the number eligible and the denominator. Do not treat completion of attendance as proof of field competence.

## Minimum review log

| Check | Result | Reviewer action |
|---|---|---|
| Row count and expected grain | To be recomputed by learner | Record the observed result and date |
| Duplicate keys | To be recomputed by learner | List keys and disposition |
| Missingness and range checks | To be recomputed by learner | Keep missing distinct from zero |
| Denominators and definitions | To be recomputed by learner | State numerator, denominator and exclusions |

Do not silently overwrite raw files. Keep any cleaned analysis copy and change log separate.

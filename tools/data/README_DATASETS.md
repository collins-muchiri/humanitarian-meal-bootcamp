# Synthetic Training Datasets

All CSV files in this folder are fictional and intended for training only. They must not be treated as operational humanitarian data or evidence about any real population.

| File | Records | Use |
|---|---:|---|
| household_baseline.csv | 180 | Baseline household profile and initial needs analysis. Contains 60 records per fictional community. |
| post_distribution_monitoring_raw.csv | 123 | Raw PDM export with planted duplicate submissions and quality issues. Preserve unchanged. |
| post_distribution_monitoring_reference.csv | 120 | Deduplicated training analysis copy with selected documented review actions. Not a gold-standard truth set. Read the DQA notes and cleaning log before using. |
| post_distribution_monitoring_dqa_log.csv | 8 | Evidence, decisions and follow-up for the PDM review exercise. |
| field_monitoring_visits.csv | 90 | Field visit completion, observed issue and follow-up practice. |
| community_feedback_log.csv | 65 | Synthetic feedback categories and response status for accountability analysis. |

## PDM file relationship

The raw PDM file has 123 rows and 120 unique submission IDs. Three submission IDs have exact duplicate rows. The analysis copy keeps one row per submission ID and records additional data quality actions in `post_distribution_monitoring_dqa_log.csv`.

The analysis copy includes a provisional household-size cross-check, a community label normalisation and three unresolved missing or invalid fields. Its changes are documented in [PDM DQA notes](POST_DISTRIBUTION_MONITORING_DQA_NOTES.md). Do not treat the file as a fully validated clean dataset.

## Safe use

- Do not merge these files with real beneficiary records.
- Preserve the raw PDM file before any cleaning.
- Document every material correction.
- Do not infer missing answers or dates without source evidence.
- Do not interpret synthetic values as estimates for a real location.
- Protect confidentiality in all reporting exercises, including when working with synthetic data.

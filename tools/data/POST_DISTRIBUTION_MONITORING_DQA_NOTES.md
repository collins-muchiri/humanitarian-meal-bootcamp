# PDM DQA Exercise Notes

## Source and analysis files

- `post_distribution_monitoring_raw.csv` is the immutable raw training export. It contains 123 rows.
- `post_distribution_monitoring_reference.csv` is a 120-row training analysis copy with exact duplicate submission rows removed and selected, documented review actions applied.
- `post_distribution_monitoring_dqa_log.csv` records each action, its evidence and whether follow-up is still required.

The reference file is not a gold-standard truth set. It is a worked analysis copy for teaching controlled corrections, missing-data handling and unresolved verification. Do not treat every change as final approval for a live humanitarian dataset.

## Reviewed records

| Submission ID | Field | Raw value | Analysis copy | Treatment |
|---|---|---|---|---|
| TUM-PDM-0015 | submission_id | Exact duplicate pair | One row retained | Remove one duplicate row from the analysis copy |
| TUM-PDM-0038 | submission_id | Exact duplicate pair | One row retained | Remove one duplicate row from the analysis copy |
| TUM-PDM-0089 | submission_id | Exact duplicate pair | One row retained | Remove one duplicate row from the analysis copy |
| TUM-PDM-0006 | household_size | 99 | 5 | Provisional cross-check against baseline household TUM-BL-0086. Confirm no household change before final use |
| TUM-PDM-0026 | community | River Bend | Riverbend C | Normalise spelling in analysis copy using the approved community label and baseline household TUM-BL-0084. Check movement history before final geographic reporting |
| TUM-PDM-0045 | interview_date | 2026-19-42 | Blank | Do not infer a date. Check original form metadata or enumerator source record |
| TUM-PDM-0013 | overall_satisfaction | Blank | Blank | Do not impute a satisfaction response |
| TUM-PDM-0074 | knows_feedback_channel | Blank | Blank | Do not copy the baseline response into PDM. Retain as missing |

## Key teaching points

1. Remove exact duplicates only after comparing all fields.
2. Preserve raw data and keep an auditable cleaning log.
3. A baseline value can support a cross-check but does not automatically prove a later PDM value.
4. Standardise a category label only when the mapping is supported and documented.
5. Do not infer an invalid date from surrounding rows.
6. Do not impute a satisfaction or awareness answer without source evidence.
7. Keep unresolved items visible in the DQA report and disclose their effect on analysis.
8. Use the reference copy only with the DQA log and stated limitations.

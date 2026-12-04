# cfm_log data dictionary

**Data status:** fully synthetic training data.
**Generation:** `generate_mmt_data.py`, NumPy seed 2026.

| Field | Type | Definition |
|---|---|---|
| `record_id` | string | Synthetic feedback record identifier. |
| `channel` | category | Feedback channel used. |
| `category` | integer 1-5 | Synthetic category code; category 5 is always referred. |
| `opened` | ISO date | Date record was opened. |
| `closed` | ISO date or blank | Completion date; blank unless status is closed. |
| `status` | category | open, in_progress, closed or referred. Referred is not closed. |
| `sex` | category | Synthetic broad sex grouping or not stated. |
| `age_band` | category | Synthetic age band or not stated. |
| `message_text` | string | Generic synthetic text only; category 5 narratives are withheld. |

Do not use this dataset for operational decisions or to infer facts about real people or places.

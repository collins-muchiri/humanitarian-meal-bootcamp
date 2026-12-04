# scouts_assessments data dictionary

**Data status:** fully synthetic training data.
**Generation:** `generate_mmt_data.py`, NumPy seed 2026.

| Field | Type | Definition |
|---|---|---|
| `trainee_id` | string | Synthetic trainee identifier. |
| `conservancy` | string | Synthetic training location. |
| `sex` | category | Synthetic sex grouping for disaggregation practice. |
| `attendance_pct` | decimal percent | Synthetic attendance percentage. |
| `species_identification_score` | integer 0-100 | Synthetic practical identification test score. |
| `certified` | yes/no | yes only if score is at least 80 and attendance at least 80 percent. |

Do not use this dataset for operational decisions or to infer facts about real people or places.

# hh_panel data dictionary

**Data status:** fully synthetic training data.
**Generation:** `generate_mmt_data.py`, NumPy seed 2026.

| Field | Type | Definition |
|---|---|---|
| `household_id` | string | Synthetic stable household identifier; T0000-T0199 are treatment households and C1000-C1199 are comparison households. |
| `treatment` | integer 0/1 | 1 treatment arm, 0 comparison arm. |
| `endline` | integer 0/1 | 1 endline, 0 baseline. |
| `round` | string | Readable round label: baseline or endline. |
| `county` | string | Synthetic study county: Marsabit or Laikipia. |
| `household_head_sex` | string | Synthetic sex category for disaggregation practice. |
| `income_kes` | integer KES | Synthetic household income measure used for the DiD exercise. |
| `fcs_*_days` | integer 0-7 | Synthetic frequency days for an FCS food group. |
| `fcs_score` | decimal | Synthetic weighted Food Consumption Score example. |

Do not use this dataset for operational decisions or to infer facts about real people or places.

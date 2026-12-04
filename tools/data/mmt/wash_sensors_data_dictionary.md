# wash_sensors data dictionary

**Data status:** fully synthetic training data.
**Generation:** `generate_mmt_data.py`, NumPy seed 2026.

| Field | Type | Definition |
|---|---|---|
| `borehole_id` | string | Synthetic borehole identifier. |
| `date` | ISO date | Synthetic daily sensor date in the 90-day training window. |
| `yield_litres` | decimal litres | Synthetic daily water yield. |
| `downtime_hours` | decimal hours | Synthetic daily downtime. |
| `quality_flag` | category | Synthetic flag: pass, review or fail. |

Do not use this dataset for operational decisions or to infer facts about real people or places.

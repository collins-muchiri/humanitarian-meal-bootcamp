# plots_transects data dictionary

**Data status:** fully synthetic training data.
**Generation:** `generate_mmt_data.py`, NumPy seed 2026.

| Field | Type | Definition |
|---|---|---|
| `plot_id` | string | Synthetic plot identifier; 96 unique plots. |
| `conservancy` | string | Marsabit North or Laikipia East simulation stratum. |
| `zone` | string | intervention or comparison designation for practice. |
| `season` | string | 2026-dry or 2027-wet synthetic season. |
| `gps_latitude` | decimal degrees | Synthetic approximate plot coordinate. |
| `gps_longitude` | decimal degrees | Synthetic approximate plot coordinate. |
| `rainfall_mm` | decimal mm | Synthetic seasonal rainfall covariate. |
| `bare_ground_pct` | decimal percent | Synthetic bare ground estimate. |
| `perennial_grass_pct` | decimal percent | Synthetic perennial grass cover estimate. |
| `transect_points` | integer | Number of line-point observations represented. |

Do not use this dataset for operational decisions or to infer facts about real people or places.

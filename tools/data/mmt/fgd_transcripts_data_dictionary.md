# fgd_transcripts data dictionary

**Data status:** fully synthetic training data.
**Generation:** `generate_mmt_data.py`, NumPy seed 2026.

| Field | Type | Definition |
|---|---|---|
| `filename` | markdown | One of six entirely synthetic English or Swahili discussion transcripts. |
| `language` | category | English or Swahili. |
| `content` | text | Short fictional training dialogue with synthetic participant labels; no real quotations. |

Do not use this dataset for operational decisions or to infer facts about real people or places.

# MMT synthetic data pack

All records and dialogue in this directory are synthetic. They do not describe real beneficiaries, staff, conservancies, boreholes or communities. Do not merge these records with real programme data.

## Regeneration

From the repository root, run:

```bash
python tools/data/mmt/generate_mmt_data.py
```

The generator uses NumPy seed `2026` and writes canonical outputs to `tools/data/mmt/`, then mirrors the data pack and documentation byte-for-byte to `website/data/mmt/`. The generator source itself is not copied into the public data directory. CSV files use UTF-8, a header row, LF line endings and stable column order.

## Files and expected grains

| Asset | Rows / files | Grain |
|---|---:|---|
| `hh_panel.csv` | 800 | 400 households x 2 rounds |
| `plots_transects.csv` | 192 | 96 plots x 2 seasons |
| `cfm_log.csv` | 340 | one feedback record per row |
| `scouts_assessments.csv` | 120 | one trainee assessment per row |
| `wash_sensors.csv` | 1,260 | 14 boreholes x 90 days |
| `fgd_transcripts/` | 6 | one synthetic dialogue per file |

The 90-day WASH sensor period is an explicit design assumption. The curriculum source specifies daily records but no duration.

## Safeguards and handling

- The CFM dataset contains generic text only. Category 5 narratives are withheld.
- Category 5 records are status `referred` and must never be counted as closed.
- A referral is not an investigation or an outcome guarantee. MEAL staff do not investigate safeguarding allegations.
- Keep raw files immutable. Store corrections in separate derived files and log each change.
- Every percentage must display its denominator.
- Do not make causal claims beyond the design strength.

Each asset has a data dictionary and a DQA note. Review both before analysis.

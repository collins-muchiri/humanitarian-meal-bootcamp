# MEAL Mastery Batch 1

This package adds the static-course infrastructure and the synthetic MMT data pack. It does not contain chapter lecture content. Chapters c01-c24 will be authored in their assigned later batches.

## Scope

- Adds the Markdown-to-static-page build pipeline and HTML template.
- Adds an infrastructure validator and dedicated Python requirements.
- Adds the Mastery stylesheet and a 24-chapter landing-page skeleton.
- Adds a separate 24-chapter catalogue with approved chapter-level hours totalling 274. The public workload label is approximately 280 hours.
- Adds a reproducible synthetic data generator with seed 2026, six datasets/assets, dictionaries, DQA notes and six synthetic FGD transcripts.
- Mirrors data and documentation byte-for-byte to `website/data/mmt/`.
- Includes an idempotent homepage patch helper. It adds the two-track hub and navigation entry without rewriting Project TUMAINI markup.

## Apply to the repository root

Extract this ZIP into the root of your existing `humanitarian-meal-bootcamp` checkout, preserving the paths.

PowerShell:

```powershell
Expand-Archive -Path .\meal-mastery-batch1.zip -DestinationPath . -Force
python -m pip install -r scripts/mastery/requirements.txt
python tools/data/mmt/generate_mmt_data.py
python scripts/mastery/patch_overview.py
python scripts/mastery/validate_mastery.py --phase infrastructure
```

Bash:

```bash
unzip -o meal-mastery-batch1.zip -d .
python -m pip install -r scripts/mastery/requirements.txt
python tools/data/mmt/generate_mmt_data.py
python scripts/mastery/patch_overview.py
python scripts/mastery/validate_mastery.py --phase infrastructure
```

Run the static site locally:

```bash
python -m http.server 8000 --directory website
```

Open `http://localhost:8000/` and `http://localhost:8000/mastery/`.

## Important notes

1. `tools/data/mmt/generate_mmt_data.py` is executable source and is intentionally not copied to the public `website/data/mmt/` directory. Dataset and documentation mirrors are byte-identical.
2. The WASH sensor dataset uses 90 days from 1 July 2026 as a simulation assumption. The curriculum source asks for daily readings but does not specify a time horizon.
3. The MMT data is synthetic. Category 5 CFM records have status `referred`, no closed date and no disclosure narrative. A referral is not a closure.
4. Do not alter existing TUMAINI localStorage keys, data files, app JavaScript, shared CSS, or the GitHub Pages deploy workflow.
5. The homepage is patched by `scripts/mastery/patch_overview.py` rather than replacing the complete current `website/index.html`. This is deliberate: the helper verifies the expected current homepage anchors and adds only the hub, nav item and stylesheet link. It stops if the homepage differs or a partial patch already exists.
6. `website/data/mastery-content.json` is the planned catalogue. No chapter HTML or lesson content is expected in Batch 1 because no `curriculum/mastery/cXX/notes.md` files exist yet.
7. Standards and legal references remain in `curriculum/mastery/VERIFY-QUEUE.md` until checked during the relevant chapter authoring batches.

## Verification performed while preparing this batch

- Python syntax compilation for all three Mastery scripts and the MMT generator.
- `scripts/mastery/validate_mastery.py --phase infrastructure` passed.
- Canonical and website dataset/documentation mirrors match byte-for-byte.
- Household panel: 800 rows, 400 households, two rounds, 200 households in each treatment x round cell.
- Recomputed DiD: KES 1,510.69; HC1 robust SE: KES 233.02; 95 percent CI: KES 1,053.97 to KES 1,967.41.
- CFM category 5 records are referred and are not counted as closed.
- Overview patch helper passed fixture and idempotency tests.
- Mastery landing-page inline JavaScript passed `node --check`.
- 24 catalogue entries and approved level-hour totals: L0 22, L1 64, L2 46, L3 56, L4 42, L5 44.

The Markdown renderer dependencies could not be installed in the preparation environment because package network access was unavailable. Install `scripts/mastery/requirements.txt` in the repository environment before running the build script. No browser or GitHub Actions run is claimed for this batch.

## Next batch

Batch 2 adds chapters c01-c04, including full notes, expanded labs, quizzes and diagram sources, plus Gate 1. Stop after Batch 2 and validate before proceeding.

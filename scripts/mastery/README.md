# MEAL Mastery build scripts

The Mastery track is a static extension of the existing website. It does not add a framework, bundler, server or build step to the GitHub Pages deployment.

## Environment

Use Python 3.10 or newer. Install the dedicated dependencies:

```bash
python -m pip install -r scripts/mastery/requirements.txt
```

## Build chapter pages

From the repository root:

```bash
python scripts/mastery/build_notes.py
```

The script reads `curriculum/mastery/cXX/notes.md`, builds `website/mastery/cXX.html`, copies Markdown source to `website/mastery/source/`, mirrors quiz banks to `website/mastery/quizzes/` and writes `website/data/mastery-content.json`. Output is deterministic for the same source files and dependencies.

## Generate the MMT synthetic data pack

```bash
python tools/data/mmt/generate_mmt_data.py
```

The script uses NumPy seed 2026, writes canonical files under `tools/data/mmt/`, mirrors data and documentation under `website/data/mmt/` and checks byte equality. The Python generator remains in `tools/data/mmt/` and is not copied into the public website data directory.

## Validate

During infrastructure setup:

```bash
python scripts/mastery/validate_mastery.py --phase infrastructure
```

After all 24 chapters, labs and quizzes exist:

```bash
python scripts/mastery/validate_mastery.py --phase complete
```

The complete phase checks the chapter metadata, quiz bank structure, synthetic data design, dataset mirror equality and course safety rules.

## Apply the overview hub

After extracting the batch package into the repository root, run:

```bash
python scripts/mastery/patch_overview.py
```

The helper makes a narrow, idempotent edit to the current `website/index.html`: it adds the Mastery navigation link, the Track A / Track B hub and crosswalk, and the additive Mastery stylesheet link. It checks expected anchor text and stops rather than editing an unexpected homepage version. It deliberately does not rewrite the existing TUMAINI page.

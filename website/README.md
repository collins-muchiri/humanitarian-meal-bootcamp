# Interactive Course Website

This folder contains the static companion website for the Humanitarian MEAL Boot Camp.

## Run locally

From the repository root:

```bash
python -m http.server 8000 --directory website
```

Open `http://localhost:8000`.

Do not open `index.html` directly with a file URL. The website loads JSON and CSV resources with fetch, so it requires a local HTTP server or GitHub Pages.

## Features

- Course dashboard and four-week overview.
- Twenty daily mission cards with local completion tracking.
- Ten searchable field decision guides.
- Browser-based data laboratory using the synthetic CSV files in `data/`.
- Eight worked examples and a ten-question self-check.
- Resource library linking to repository source materials and official standards.
- Local browser storage for progress and quiz answers. No learner account or remote tracking is used.

## Data synchronisation

The five CSV files in `data/` are static copies of the canonical synthetic datasets under `../tools/data/`. When a root dataset changes, update the corresponding website copy in the same pull request and run the website smoke test.

The PDM analysis copy is not a gold-standard truth set. Read the canonical DQA notes and log before changing it.

## Tests

Run:

```bash
node website/scripts/smoke-test.mjs
```

The GitHub Pages workflow runs this validation before deployment.

## Accessibility and privacy

The site uses semantic navigation, keyboard-accessible controls, focus states, reduced-motion support and responsive layouts. Progress is stored in local browser storage only. Never enter real beneficiary data.

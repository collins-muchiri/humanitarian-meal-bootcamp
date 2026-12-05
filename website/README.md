# Interactive MEAL Field Lab

This folder contains the static learning website for the comprehensive Humanitarian MEAL curriculum.

## Run locally

```bash
python -m http.server 8000 --directory website
```

Open `http://localhost:8000`.

Do not open `index.html` directly with a file URL. The website loads JSON and CSV resources with fetch, so it requires a local HTTP server or GitHub Pages.

## Learning content

- Full curriculum: 15 modules and 60 lessons across Foundation, Practitioner and Advanced levels.
- Four learner routes: beginner, working practitioner, advanced practitioner/lead and the accelerated 20-day boot camp.
- Seven portfolio projects with workflows, deliverables and assessment criteria.
- Existing 20 daily Project TUMAINI missions, searchable decision guides and worked examples.
- Browser-based data laboratory using synthetic CSV files in `data/`.
- Knowledge check and official reference library.
- Local module and daily mission progress stored in browser localStorage only.

The full learning route is approximately 240 hours: 204 module hours plus 36 portfolio hours. The 20-day boot camp is approximately 110 hours and is a compressed route, not a replacement for the advanced modules.

## Content maintenance

The course catalogue and website learning content are stored in `data/course-content.json`. Primary curriculum source documents are in `../curriculum/`. When changing module titles, lesson outcomes, pathway descriptions or portfolio project requirements, update the JSON and Markdown sources in the same pull request.

The five CSV files in `data/` are static copies of the canonical synthetic datasets under `../tools/data/`. When a root dataset changes, update the corresponding website copy in the same pull request and run the website smoke test.

The PDM analysis copy is not a gold-standard truth set. Read the canonical DQA notes and log before changing it.

## Decision-first notes

The public course page [Decision-first MEAL notes](decision-first-notes.html) contains 24 MEAL Mastery chapter cards and 20 Project TUMAINI day cards. The canonical Markdown source is `../curriculum/DECISION_FIRST_NOTES.md`. All figures in these examples are synthetic training data.

## Tests

Run:

```bash
node website/scripts/smoke-test.mjs
```

GitHub Actions also runs browser checks in Chromium on desktop and mobile viewports.

## Accessibility and privacy

The site uses semantic navigation, keyboard-accessible controls, focus states, reduced-motion support and responsive layouts. Module and daily mission progress are stored in local browser storage only. No learner account or server-side progress tracking is used. Never enter real beneficiary data.

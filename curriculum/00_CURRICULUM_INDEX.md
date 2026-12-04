# Curriculum Master Index

This index organises the boot camp curriculum into five learning layers so facilitators and participants can find each resource quickly. All simulation content belongs to fictional Project TUMAINI and uses synthetic training records only.

## How the curriculum is organised

| Layer | Purpose | Where to look |
|---|---|---|
| 1. Orientation | Programme purpose, structure, daily rhythm and assessment rules | `00_PROGRAMME_OVERVIEW.md`, `facilitators/FACILITATOR_HANDBOOK.md` |
| 2. Daily missions | Twenty daily missions with session plans and mission cards | `facilitators/20_DAY_DETAILED_SESSION_PLANS.md`, `facilitators/20_DAILY_MISSION_CARDS.md`, `curriculum/DAY_TASK_BREAKDOWNS.md` |
| 3. Decision guides | Field-ready decision support tools | `curriculum/DECISION_GUIDES.md` |
| 4. Real-world anchors | Humanitarian standards, public data sources and localised scenarios | `curriculum/REAL_WORLD_CONTEXT.md` |
| 5. Evidence and assessment | Rubrics, tests, capstone, worked examples and competency tracking | `assessments/`, `curriculum/WORKED_EXAMPLES.md`, `curriculum/COMPETENCY_MAP.md` |

## Four-week journey

| Week | Days | Focus | Week output |
|---|---|---|---|
| 1. Design the response | 1 to 5 | Context, needs, participation and programme logic | Needs assessment pack, stakeholder plan, theory of change and logframe |
| 2. Build the system | 6 to 10 | Indicators, MEAL plan, tools and field readiness | Indicator register, MEAL plan, tested Kobo form and deployment pack |
| 3. Operate the system | 11 to 15 | Data quality, analysis, reporting and accountability | Clean analysis copy, DQA report, dashboard, feedback mechanism and action tracker |
| 4. Evaluate and improve | 16 to 20 | Evaluation, learning and integration | Evaluation pack, learning brief, management response and capstone portfolio |

## Prerequisite chain

Each day consumes outputs from earlier days. Facilitators should confirm that the prerequisite product exists before starting a mission.

Day 01 context brief and responsibility matrix feeds Day 02 standards checklist, then Day 03 assessment plan, Day 04 stakeholder register, Day 05 theory of change and logframe, Day 06 indicator register, Day 07 MEAL plan, Day 08 household tool and KII guide, Day 09 tested Kobo form, Day 10 deployment pack, Day 11 analysis copy and DQA report, Day 12 analysis report, Day 13 dashboard, Day 14 feedback mechanism, Day 15 adaptive management review, Day 16 evaluation ToR and matrix, Day 17 methodology and sampling plan, Day 18 evaluation report draft, Day 19 learning brief and management response, and Day 20 integrated portfolio.

## Simulation community labels

The datasets use Maji A, Kijani B and Riverbend C as canonical community labels. The PDM raw file contains one variant, River Bend, which should be normalised only in a documented analysis copy after checking the household record. Other PDM versus baseline community differences require investigation and must not be automatically overwritten.

## Using the curriculum with the interactive course website

The [live interactive website](https://collins-muchiri.github.io/humanitarian-meal-bootcamp/) in the `website/` directory is a companion for self-paced preparation and revision. It provides:

1. Course dashboard with the four-week journey and local progress.
2. Daily lessons linked to the session plans, missions and deliverables.
3. Decision guide practice with scenario-based choices.
4. Data lab using the committed synthetic CSV records.
5. Worked examples with visible calculations and limitations.
6. Knowledge checks and competency self-assessment.
7. Resource library for handbooks, templates and official references.

Browser-only progress and quiz tracking remain local to the participant's device. The site does not collect beneficiary data or transmit individual learner progress to an external service. See [website setup and maintenance](../website/README.md).

## Version notes

- v1.0: Original 20-day programme package.
- v1.1: Added the curriculum guidebook layer: day task breakdowns, decision guides, real-world context, competency map, worked examples and glossary. Added synthetic dataset checks and direct links to official humanitarian standards and data sources.
- v1.2: Added the interactive course website with daily lessons, decision tools, browser-based data lab, worked examples, quiz and local progress tracking.

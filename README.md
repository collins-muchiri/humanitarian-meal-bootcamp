# Humanitarian MEAL Boot Camp

A progressive 15-module curriculum for Monitoring, Evaluation, Accountability and Learning (MEAL), from beginner foundations to advanced humanitarian practice, with an accelerated 20-day field boot camp.

**Open the live interactive course website:** [MEAL Field Lab](https://collins-muchiri.github.io/humanitarian-meal-bootcamp/)

Participants work as a MEAL unit supporting the fictional Project TUMAINI flood response. Each daily mission produces a practical output that contributes to one integrated MEAL system.

## Programme at a glance

| Item | Design |
|---|---|
| Full curriculum | 15 modules and 60 lessons across 3 levels |
| Full workload | 240 hours: 204 module hours plus 36 portfolio hours |
| Typical duration | Approximately 24 weeks part time |
| Accelerated route | 4 weeks, 20 working days and approximately 110 hours |
| Portfolio | 7 cumulative projects and individual capstone defence |
| Delivery | Self-paced, in person, online or hybrid |
| Assessment | Competency-based practical work, simulations, portfolio and capstone |

## Four-week structure

| Week | Focus | Main outputs |
|---|---|---|
| 1 | Design the response | Context analysis, needs assessment, stakeholder map, theory of change and logframe |
| 2 | Build the MEAL system | Indicator reference sheets, MEAL plan, KoboToolbox form and fieldwork procedures |
| 3 | Operate the system | Documented analysis copy, DQA report, analysis, dashboard, feedback mechanism and action tracker |
| 4 | Evaluate and improve | Evaluation ToR, matrix, report, learning brief, management response and capstone |

## Project simulation

Project TUMAINI is a fictional 12-week flood response supporting a planned 600 households across three fictional communities. All case details and datasets are synthetic.

## Decision-first notes

Use the [44 one-page decision-first notes](curriculum/DECISION_FIRST_NOTES.md) for both Project TUMAINI's 20-day boot camp and the 24-chapter MEAL Mastery track. Each note starts with a real synthetic training artefact, explains the decision in plain language, names a common wrong intuition and includes optional formalism. The cohort revision rule uses de-identified learner questions; the operational community feedback dataset is not treated as learner feedback.

## Start here

1. Read the [Curriculum Master Index](curriculum/00_CURRICULUM_INDEX.md) and [Master Curriculum](curriculum/MASTER_CURRICULUM.md).
2. Choose a route in [Learning Pathways](curriculum/LEARNING_PATHWAYS.md): beginner, working practitioner, advanced or accelerated.
3. Review the [Programme Overview](00_PROGRAMME_OVERVIEW.md) and [Assessment Framework](curriculum/ASSESSMENT_FRAMEWORK.md).
4. Facilitators should use the [Facilitator Handbook](facilitators/FACILITATOR_HANDBOOK.md), [20 Day Session Plans](facilitators/20_DAY_DETAILED_SESSION_PLANS.md) and [Implementation Checklist](facilitators/IMPLEMENTATION_CHECKLIST.md).
5. Participants should use the [Participant Handbook](participants/PARTICIPANT_HANDBOOK.md), [Reflection Journal](participants/DAILY_REFLECTION_JOURNAL.md) and [Portfolio Guide](participants/PORTFOLIO_GUIDE.md).
6. Run the [20 Daily Mission Cards](facilitators/20_DAILY_MISSION_CARDS.md) in sequence.
7. Use the [Day Task Breakdowns](curriculum/DAY_TASK_BREAKDOWNS.md) and [Decision Guides](curriculum/DECISION_GUIDES.md) to prepare and justify daily work.
8. Use the [Real World Context Guide](curriculum/REAL_WORLD_CONTEXT.md) and [Worked Examples](curriculum/WORKED_EXAMPLES.md) for standards, source links and practical analysis.
9. Complete the [KoboToolbox Exercise](tools/kobo/KOBO_EXERCISE_GUIDE.md) using synthetic submissions only. The [survey](tools/kobo/xlsform_source/survey.csv), [choices](tools/kobo/xlsform_source/choices.csv) and [settings](tools/kobo/xlsform_source/settings.csv) are portable XLSForm source sheets.
10. Work through the [Data Exercises](tools/data/DATA_EXERCISES.md), [Dataset Guide](tools/data/README_DATASETS.md) and [MEAL Workbook Blueprint](tools/templates/MEAL_WORKBOOK_BLUEPRINT.md).
11. Use the [Assessment Rubrics](assessments/ASSESSMENT_RUBRICS.md), [Pre and Post Test](assessments/PRE_POST_TEST.md) and [Capstone Assessment](assessments/CAPSTONE_ASSESSMENT.md).

## Curriculum guidebook

The progressive curriculum adds 15 modules and 60 lessons across Foundation, Practitioner and Advanced levels. The guidebook includes:
- Master index, learning pathways and competency map.
- Module-by-module objectives, theoretical frameworks, practical exercises and assessments.
- Seven cumulative portfolio projects and an assessment framework.
- Official standards and technical references.
- Twenty detailed day task breakdowns, ten operational decision guides and eight worked examples using the committed synthetic datasets.

## Data and DQA resources

The repository includes a synthetic baseline, raw PDM export, PDM analysis copy, PDM quality review log, field monitoring visits and community feedback records.

The raw PDM export contains 123 rows and 120 unique submission IDs. Three exact duplicate pairs are documented. The PDM analysis copy is a training artefact, not a gold-standard truth set. Selected changes are provisional or remain unresolved. Always read [PDM DQA Notes](tools/data/POST_DISTRIBUTION_MONITORING_DQA_NOTES.md) and the [PDM DQA Log](tools/data/post_distribution_monitoring_dqa_log.csv) before using the analysis copy.

## Interactive course website

The interactive course website is in `website/`. It provides the complete module catalogue, learner pathways, seven portfolio projects, the accelerated daily missions, searchable decision guides, a browser-based data laboratory, worked examples, knowledge checks and local progress tracking.

- Run locally with `python -m http.server 8000 --directory website` and open `http://localhost:8000`.
- Read the [website guide](website/README.md) for local setup and maintenance.
- The site is deployed through the single GitHub Pages workflow after the website pull request is merged.
- Progress and quiz answers remain in local browser storage. The site does not collect beneficiary data or transmit learner progress.

## Professional safeguards

- Use synthetic training data only.
- Do not add real beneficiary names, contact details or identifying information.
- Do not merge synthetic training data with live beneficiary data.
- Keep sensitive safeguarding cases out of routine MEAL trackers and dashboards.
- Follow the organisation's authorised safeguarding and referral procedures.
- Preserve raw datasets and document all material corrections.
- Do not infer missing answers or dates without source evidence.
- Report uncertainty, data limitations and methodological assumptions honestly.
- Localise targets, response timeframes, referral pathways, retention periods and legal requirements before operational use.

This training package does not replace organisational policies, local legal requirements, technical review or specialist safeguarding procedures.

## Core references

- [Core Humanitarian Standard 2024](https://www.corehumanitarianstandard.org/the-standard)
- [Sphere Handbook](https://spherestandards.org/handbook/)
- [OECD DAC Evaluation Criteria](https://www.oecd.org/en/topics/sub-issues/development-co-operation-evaluation-and-effectiveness/evaluation-criteria.html)
- [ALNAP](https://alnap.org/)
- [OCHA Centre for Humanitarian Data](https://centre.humdata.org/data-policy/)
- [KoboToolbox Support](https://support.kobotoolbox.org/)

## Contributing

Issues and pull requests are welcome. Do not commit real personal data, credentials, restricted humanitarian information or sensitive case records.

## Licence

Unless a licence is added, original training materials remain under the copyright of the repository owner. Third-party standards, datasets, logos and resources remain subject to their respective licences and terms.

## Research and validation evidence

- [Evidence-led case study](docs/EVIDENCE_CASE_STUDY.md): Executed read-only analysis of committed synthetic Project TUMAINI training datasets.
- [Reproducible experiment](docs/evidence_experiment.py) and [improvement register](docs/improvement_register.csv).
- Results are bounded to the documented experiment; production impact is not claimed.

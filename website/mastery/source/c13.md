---
id: c13
title: "Monitoring Operations"
level: "L2"
hours: 12
prerequisites:
  - c06
  - c11
outcomes:
  - "Design a monthly monitoring routine with named owners, dates and quality assurance steps."
  - "Apply field data quality assurance through validation rules, spot checks and back-checks."
  - "Manage exceptions in sensor and field data streams with documented owners, resolutions and annotations."
  - "Maintain a tracker summary that reports timeliness, completeness and quality flags honestly."
verified_on: "2026-12-05"
sources:
  - "https://handbook.corehumanitarianstandard.org/en/chs/2024"
  - "https://www.oecd.org/en/publications/development-co-operation-tips-tools-insights-practices_be69e0cf-en/managing-for-sustainable-development-results_8e326a5d-en.html"
  - "https://spherestandards.org/handbook/"
datasets_used:
  - plots_transects
  - wash_sensors
gate: null
---

# C13: Monitoring Operations

## 1. Why this matters (MMT scenario)

Two data streams arrive at MMT every month: community scouts uploading line-point intercept results from ecological plots, and sensors reporting daily yield and downtime from 14 boreholes in Programme B. Both look automatic, and both fail quietly. A scout records bare ground on a plot that was never visited. A borehole sensor logs nine days of downtime that nobody investigates because "the data will fix itself next month". By the time the quarterly dashboard is due within 15 calendar days of quarter-end, the tracker is a mixture of verified numbers, unexamined flags and missing rows, and nobody can say which is which. Monitoring operations is the discipline that prevents this: a calendar with owners, quality assurance at the point of entry, an exception workflow that resolves or annotates every flagged record, and a tracker that reports completeness and quality honestly instead of presenting a polished guess.

## 2. Definitions

- **Monitoring routine:** The recurring calendar of data collection, validation, review and reporting events, each with a named owner.
- **Data flow:** The path a record travels from the point of capture to storage, analysis, tracker and decision forum.
- **Validation rule:** A check applied to data on submission, such as permitted ranges, mandatory fields and allowed category values.
- **Spot check:** An unannounced observation of a sample of data collection events to verify that field teams follow the protocol.
- **Back-check:** Re-contacting a sample of respondents or sites to confirm the visit happened and key answers are correct.
- **Tracker dashboard:** The standing management view of timeliness, completeness and quality that supports monthly decisions.
- **Quality flag:** An automated or assigned marker on a record, such as pass, review or fail, that routes it into an exception workflow.
- **Exception management:** The documented process of investigating flagged records, then resolving, correcting or annotating them with an owner and a date.
- **Completeness:** The count of records received against the count expected under the design.
- **Timeliness:** Whether data events happened by the date the routine committed to.
- **Missing data:** Expected records that did not arrive; they are listed and explained, never inferred silently.
- **Outlier:** A value far from the plausible range that is investigated against protocol and context before it is believed or corrected.

## 3. Core theory

### 1. A routine is a calendar with owners, not an intention

A monitoring plan becomes operations when every data event has a date, an owner and a quality step. MMT's Programme A example: scouts submit transect results per plot in the monitoring season; the field officer validates submissions weekly; the MEAL officer runs the completeness check monthly; the tracker updates before the quarterly conservancy review. Programme B works on a fixed beat: sensor data arrive daily, the WASH officer reviews the exception list weekly, and the quarterly dashboard is due within 15 calendar days of quarter-end (PROVISIONAL simulation assumption). The test of a routine is simple: ask who notices, and by when, if a step does not happen. If the answer is "whoever remembers", the routine does not exist yet.

### 2. Quality assurance happens at the point of entry

Data quality is cheapest to fix on the day of collection and nearly impossible after the quarter closes. Validation rules run on submission: percentages within 0 to 100, dates within the expected season, transect points matching the agreed count of 100 per transect line as in the plots protocol, downtime between 0 and 24 hours. Spot checks then observe a sample of collection events: a supervisor watches a scout lay transects and count points, comparing the recorded result with the protocol. Back-checks re-contact a sample: a different team member revisits a household or a water point to confirm the visit happened and key answers hold. The pattern matters more than the volume: a small, unannounced, well-documented QA sample beats a full but predictable re-survey that field teams simply prepare for.

### 3. Automated streams still need human review

Sensor data feel trustworthy because nobody types them, but sensors fail in their own ways: a logger disconnects, a calibration drifts, a pipe changes without the sensor noticing. The wash_sensors stream is 1,260 rows: 14 boreholes across 90 days from 1 July 2026 (simulation assumption), with daily yield_litres, downtime_hours and a quality_flag of pass, review or fail. The flag is a routing instruction, not a verdict. Pass rows enter the tracker; review rows open a question; fail rows stop being counted until resolved. In c09 the review workflow was introduced; this chapter makes it operational: every non-pass row must reach an exception list, every exception needs an owner, and the resolution, correction or annotation must be dated before the dashboard is published.

### 4. Ecological monitoring runs on protocol discipline

The plots_transects stream holds 96 plots observed in two seasons, 192 plot-season records, with bare_ground_pct and perennial_grass_pct estimated by line-point intercept across 3 transects of 100 points per plot. Operations quality here means the method is repeatable: same plot identifiers, same season windows, same threshold arithmetic. The programme convention says a plot meets the recovery threshold only when bare ground is below 20 percent AND perennial grass cover is at least 35 percent, and that threshold belongs to the programme, not to universal ecology. The operational checks are completeness (all 96 plots in both seasons), protocol adherence (spot-checked transects), and comparability (dry season compared with dry season, wet with wet). When a season's figures look implausible against rainfall context, the outlier is investigated before it enters the outcome indicator.

### 5. Exception management: flag, own, resolve or annotate

An exception is a fact that needs a decision, and management means the decision is recorded. The workflow has four steps. Flag: the validation rule or quality flag marks the record. Own: a named staff member takes the exception with a due date. Resolve or annotate: the team either fixes the record through verification and correction (with the correction logged, as in c11) or annotates it as unverified, excluded or explained. Update: the tracker shows the outcome, and the dashboard reports flagged and excluded rows rather than deleting them. Two boundaries matter. First, MEAL staff correct data but never edit evidence to look clean. Second, exceptions that involve sensitive complaints or safeguarding concerns leave the monitoring workflow entirely and follow the c10 referral pathway; MEAL staff never investigate those.

### 6. Missing data and honest completeness

Completeness is received against expected: 1,260 sensor rows expected and received is 100 percent for the quarter's window; 96 plots against an expected 96 in a season is the ecological equivalent. Anything less is listed, with reasons: a borehole logger offline, a plot inaccessible after rains, a form failed validation. Missing data are never filled by invention. Where estimation is genuinely defensible, the method and its uncertainty are documented, and the estimate is labelled as such in every product. The tracker shows completeness and timeliness beside the results, because a beautiful percentage built on 60 percent of expected records is a misleading percentage. This is the operational face of the CHS commitments: communities and duty-bearers receive information they can trust, and that trust is built on visible completeness, not on smooth presentation.

## 4. Worked examples

**Example 1: the Programme B sensor quarter.** The window runs 1 July to 28 September 2026 (simulation assumption) across 14 boreholes, giving 1,260 expected sensor rows, all received. The flag summary is 1,148 pass (91.1 percent), 83 review (6.6 percent) and 29 fail (2.3 percent), so 112 rows, 8.9 percent of sensor-days, are non-pass. The exception list shows the burden is uneven: BH04 and BH05 each carry 12 non-pass days while BH01, BH07 and BH13 carry 3, and the highest recorded downtime in the window is 10.59 hours. The WASH officer owns the BH04 and BH05 exceptions with a resolution due before the dashboard; the dashboard reports the flag shares with their denominator, names the exceptions still open, and does not present the quarter as clean by quietly dropping the 112 rows.

**Example 2: the ecological season close-out.** At the end of a season the field officer checks that 96 plots each have a record; 192 plot-season rows exist across the two seasons, so completeness is 100 percent and any missing plot would have stopped the close-out. The threshold tally for the 2026-dry season is 2 of 48 intervention plots and 2 of 48 comparison plots meeting the recovery threshold, 4.2 percent of plots per zone, against the Outcome 1 baseline of 22 percent. In 2027-wet the intervention plots reach 13 of 48 (27.1 percent) and comparison plots 7 of 48 (14.6 percent). The operations lesson is comparability: the dry-season figures are not a failure against a wet-season figure or against the annual target without seasonal context, and the tracker stores season beside every plot record so no cross-season comparison is made by accident.

## 5. Diagram

![Accessible conceptual diagram for Monitoring Operations. The visual summarises the routine from schedule to action with the quality gate in the middle; editable Mermaid source is in curriculum/mastery/diagrams/c13.mmd.](diagrams/c13.svg)

```mermaid
flowchart TD
  A[Field schedule] --> B[Data collected on time]
  B --> C[Validation and QA]
  C --> D{Quality gate}
  D -->|pass| E[Tracker dashboard]
  D -->|review or fail| F[Exception list]
  F --> G[Resolve or annotate]
  G --> E
  E --> H[Management action]
  H --> I[Decision and follow-up]
  I --> A
  M[Missing data log] -. note .-> E
```

## 6. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Fail rows vanish before the dashboard | Exceptions deleted instead of managed. | Route every non-pass row to the exception list; resolve or annotate with owner and date. |
| Completeness counted from submitted forms only | Expected records are never enumerated. | Compare received against expected: 1,260 sensor rows, 96 plots per season. |
| Dry season compared with wet season results | Season stored without comparability rules. | Keep season beside every record and compare within season. |
| Spot checks announced a month ahead | QA becomes theatre the field team prepares for. | Keep a small, unannounced, documented QA sample. |
| Missing data silently averaged over | Gaps filled by arithmetic rather than decisions. | List missing records with reasons; label any defensible estimate as an estimate. |
| Exceptions drift for months without owners | No named owner or due date per flag. | Assign owner and due date at flagging; review the list weekly. |

## 7. Lab brief

Build a monitoring operations pack for MMT. Include a monthly routine calendar with owners and dates for the plots and wash_sensors streams; a validation rule set applied at submission; a spot-check and back-check protocol with sampling approach and documentation; an exception log covering the wash_sensors review and fail rows and plots completeness, with owners, resolutions and annotations; and a tracker summary that reports timeliness, completeness and quality flags with denominators, including the 1,260-row sensor window from 1 July 2026 (simulation assumption) and the 96-plot, two-season workflow.

## 8. Ethics and safeguards

All examples and organisations in this course are fictional. Use synthetic data only. Monitoring data can expose people: plot coordinates, borehole usage patterns and household visits all reveal behaviour, so access stays limited to roles that need it and publication follows the aggregation and small-cell rules from c10. Never edit a record to make a dashboard look better; corrections are verified, logged and dated. Report completeness, quality flags and missing data alongside results so readers can see what stands behind each number, and never present a percentage without its denominator. If monitoring contact surfaces a sensitive complaint or safeguarding concern, stop, follow the authorised survivor-centred referral pathway, and hand the matter to trained staff; MEAL staff do not investigate. Treat scouts and community monitors as accountable professionals: QA samples are announced as a right of process, not used to ambush or blame individuals.

## 9. Checkpoint and next step

- [ ] I can build a monitoring calendar with owners, dates and quality steps for two data streams.
- [ ] I can design validation rules, spot checks and back-checks that fit field realities.
- [ ] I can run an exception workflow that resolves or annotates every flagged record.
- [ ] I have checked the source links and recorded any version-sensitive requirements.

**Next:** c14. Complete the lab before moving on.

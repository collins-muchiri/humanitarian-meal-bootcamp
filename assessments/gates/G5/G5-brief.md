# G5: Accountability and Learning Gate

## Purpose

Demonstrate that you can design and operate the accountability and learning layers of MMT's MEAL system. G5 assesses chapters c19 to c21: an AAP system design with CFM analysis, a learning and adaptive management plan, and a sector playbook with a biodiversity MRV monitoring plan. It is a performance assessment, not a recall quiz. Reviewers look for a closed loop they can trace from evidence to decision, and a monitoring claim they can verify from raw records.

## Scenario facts

MMT is a fictional Kenyan NGO with HQ in Nairobi and field offices in Marsabit and Lodwar, 64 staff and three grants. Programme A is Rangelands and Conservancy Livelihoods in Marsabit and Laikipia, a simulation grant of EUR 2.4 million for 2026-2029 with a 7 percent MEAL ceiling (EUR 168,000). The scenario includes 40 percent of target areas with unreliable connectivity, two donor audits due organisation-wide, politically sensitive county relationships and low female representation in conservancy committees. The CHS 2024 is the accountability reference; verify the current handbook version at use time.

The synthetic cfm_log holds 340 records across categories 1 to 5. The 42 category 5 records are always status referred with no closed date; a referral is not a closure. Of the 298 routine records, 208 are closed (69.8 percent) and 90 are open or in progress. Mean time to close is 9.0 days and 33 of 208 closed records exceed a 14-day service standard, which is a PROVISIONAL simulation assumption.

plots_transects holds 96 unique plots across two seasons (2026-dry and 2027-wet) with bare_ground_pct and perennial_grass_pct from 0 to 100. The recovery threshold requires bare ground below 20 percent AND perennial grass cover at least 35 percent, measured by line-point intercept with 3 transects x 100 points per plot. The threshold is a programme convention, not a universal ecological standard. scouts_assessments holds 120 trainees, certified only when the species identification score is at least 80 AND attendance is at least 80 percent.

## Required submissions

1. **AAP system design (c19):** information provision, participation routes, feedback channels with access trade-offs, response standards, roles and responsibilities, the safe referral boundary for category 5 records, and alignment with the CHS 2024 accountability definition.
2. **CFM closing-the-loop analysis (c19):** from cfm_log.csv, the closure rate over the 298 routine records, the time-to-close distribution with standard breaches, channel equity by sex and age band, the not-stated rate, the monthly trend, and category 5 reported strictly as referral volumes. Every finding carries a commitment with owner and due date.
3. **Learning and adaptive management plan (c20):** three to five bounded learning questions with evidence sources, a review calendar anchored to grant rhythms, an adaptation trigger register, a decision log with at least three entries including one completed adaptation, and a blame-free after-action review protocol.
4. **Sector playbook practice note (c21):** one sector relevant to MMT, with an indicator menu of at least five fully defined indicators, field checklists, referral routes, localisation columns, version and review date, and UNVERIFIED markers on policy dependencies.
5. **Biodiversity MRV monitoring plan (c21):** the Outcome 1 indicator from plots_transects with season-specific denominators and method, the scout certification pipeline embedded in the QA chain with retained spot checks and back-checks, a provenance note, and the community contestation route through the feedback system.

## Canonical Programme A results

| Level | Result and indicator | Baseline | Target |
|---|---|---:|---:|
| Impact | Percentage of households with acceptable Food Consumption Score in lean season | 41% | 60% |
| Outcome 1 | Percentage of monitored plots meeting recovery threshold | 22% | 55% |
| Outcome 2 | Percentage of members reporting transparent conservancy revenue distribution | 34% | 75% |
| Output 1.1 | Conservancies with approved and enforced seasonal grazing plans | 0 | 8 |
| Output 1.2 | Scouts scoring at least 80% on field competency test | 0 | 120 |
| Output 2.1 | Conservancies publishing quarterly revenue postings | 0 | 8 |

Canonical MRV and feedback figures: in the simulation data, 4 of 96 plots (4.2 percent) meet the recovery threshold in 2026-dry and 20 of 96 (20.8 percent) in 2027-wet; mean bare ground moves from 34.5 to 27.3 percent and mean perennial grass from 29.4 to 39.5 percent between seasons. In scouts_assessments, 47 of 120 trainees (39.2 percent) are certified, including 11 of 30 female trainees (36.7 percent) and 36 of 90 male trainees (40.0 percent). These simulation values are context for the trajectory toward the logframe targets, not substitutes for them.

## Assessment rubric

| Criterion | Weight | Pass evidence |
|---|---:|---|
| AAP system design quality | 20% | Information, participation, channels, standards, roles and the referral boundary are specified and CHS-aligned. |
| CFM analysis accuracy | 20% | Closure rate, time to close, equity and trends reproduce from cfm_log.csv; referrals are never counted as closures. |
| Learning plan and decision log | 20% | Questions are bounded, triggers pre-agreed, entries carry evidence, owners, dates and follow-up, and adaptation is distinguished from target tampering. |
| Playbook applicability and localisation | 15% | Indicator menu is complete, checklists usable, localisation columns filled, version and owner recorded. |
| MRV plan technical quality | 15% | Season-specific denominators, method, QA chain with certification rule and retained spot checks, provenance and contestation route. |
| Communication, ethics and auditability | 10% | Artefacts are clear and traceable; no sensitive narrative or personal data; UNVERIFIED markers used correctly. |

**Pass rule:** 70 percent overall AND no critical failure. Critical failures are: counting a referral as a closure; no safe referral boundary or MEAL staff performing investigation; sensitive category 5 narrative or personal data exposed in any artefact; an undocumented target change presented as adaptation; a specific Kenyan policy claim made without an UNVERIFIED marker; or a causal claim drawn from monitoring data alone.

## Reviewer questions

- Where in your CFM analysis could a referral be mistaken for a closure, and how does the pack prevent it?
- Which learning question changed a decision in your plan, and what evidence would have blocked that decision?
- How would the AAP system reach women and mobile households, given the channel use gaps in the data?
- What can a complainant contest about plot findings, and through which route?
- Which Kenyan policy dependencies did you mark UNVERIFIED, and how will you verify them at use time?
- What would a donor auditor test first in your category 5 handling, and what records would satisfy them?

## Submission checklist

- [ ] All five artefacts are submitted.
- [ ] Referral volumes are reported separately from closures, with closure dates required as proof.
- [ ] No restricted narrative or personal detail appears in any artefact.
- [ ] Every adaptation has a decision-log entry with evidence, owner, due date and follow-up.
- [ ] Target changes are absent, or documented as amendments with donor agreement.
- [ ] Kenyan policy claims carry UNVERIFIED markers and the verify-current-version rule.
- [ ] The recovery threshold is described as a programme convention with its method.
- [ ] Version, author and review date are recorded on every artefact.

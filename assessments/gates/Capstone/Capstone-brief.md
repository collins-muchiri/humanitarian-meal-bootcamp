# Capstone: Full MEAL System Defence

## Purpose

Demonstrate that you can assemble, present and defend a complete, coherent MEAL system for MMT, integrating the whole track from c01 to c24. The Capstone is a graduation defence, not a recall quiz: you submit the integrated system artefacts, present the system to a panel, answer panellist questions, and complete a Q&A self-assessment. It is scored against the rubric below with a pass rule of 70 percent overall AND no critical failure.

## Scenario facts

MMT is a fictional Kenyan NGO with HQ in Nairobi and field offices in Marsabit and Lodwar, 64 staff and three grants. Programme A is Rangelands and Conservancy Livelihoods in Marsabit and Laikipia: EUR 2.4 million for 2026-2029 with a MEAL budget ceiling of 7 percent, equivalent to EUR 168,000. Programme B expects a quarterly WASH dashboard within 15 calendar days of quarter-end (PROVISIONAL simulation assumption). Programme C expects six-month progress reports on 30 June and 31 December (PROVISIONAL simulation assumption). The scenario includes 40 percent of target areas with unreliable connectivity, two donor audits due across the organisation, politically sensitive county relationships and low female representation in conservancy committees.

## Canonical Programme A results

| Level | Result and indicator | Baseline | Target |
|---|---|---:|---:|
| Impact | Percentage of households with acceptable Food Consumption Score in lean season | 41% | 60% |
| Outcome 1 | Percentage of monitored plots meeting recovery threshold | 22% | 55% |
| Outcome 2 | Percentage of members reporting transparent conservancy revenue distribution | 34% | 75% |
| Output 1.1 | Conservancies with approved and enforced seasonal grazing plans | 0 | 8 |
| Output 1.2 | Scouts scoring at least 80% on field competency test | 0 | 120 |
| Output 2.1 | Conservancies publishing quarterly revenue postings | 0 | 8 |

For the recovery threshold, a plot qualifies only when bare ground is below 20 percent AND perennial grass cover is at least 35 percent. The threshold is a programme convention for this simulation, not a universal ecological standard. The method is line-point intercept using 3 transects x 100 points per plot.

Additional canonical evidence facts:

- hh_panel DiD on income: KES 1,510.69; HC1 robust SE KES 233.02; 95 percent CI KES 1,053.97 to 1,967.41. Interpret within the two-round panel design; no causal overclaim.
- Scouts certification requires species identification score of at least 80 AND attendance of at least 80 percent; both conditions must hold.

## Evidence base: the six datasets

| Dataset | Grain | Role in the defended system |
|---|---|---|
| hh_panel.csv | 800 rows: 400 households x 2 rounds, 200 per treatment x round cell | Income outcome analysis; DiD estimate |
| plots_transects.csv | 192 rows: 96 plots x 2 seasons | Outcome 1 recovery threshold monitoring |
| cfm_log.csv | 340 feedback records, categories 1 to 5 | AAP loop; category 5 referred, never closed |
| scouts_assessments.csv | 120 trainee assessments | Output 1.2 certification pipeline |
| wash_sensors.csv | 1,260 rows: 14 boreholes x 90 days from 1 July 2026 (simulation assumption) | Programme B digital monitoring with quality-flag review |
| fgd_transcripts/ | 6 transcripts: 3 English, 3 Swahili | Qualitative depth, translation and coding practice |

Any open-standard or legal claim in the pack, such as IATI details, must be marked UNVERIFIED with "verify current standard version at use time" beside it.

## Required submissions

1. **Integrated system dossier:** MEAL charter, Programme A logframe, Theory of Change, PIRS and field protocols, mutually consistent, versioned and traced to at least one canonical result across all layers (builds on c01-c06 and c21).
2. **Data and analysis pack:** dataset map at correct grains, sampling and method notes, key analyses with denominators and limitations, including the hh_panel DiD walkthrough, the plots recovery threshold workflow, the scouts certification pipeline and the fgd coding frame (c07-c18).
3. **AAP and learning pack:** CFM loop with safe category 5 referral, closing-the-loop evidence to communities, decision logs, after-action reviews and learning products (c19-c20).
4. **Digital and data governance pack:** pipeline and dashboard design with named decision owners, interoperability note with UNVERIFIED marks, data protection boundaries and responsible automation guardrails (c09, c10, c13, c14, c22).
5. **Defence presentation and panellist Q&A self-assessment:** a 15-20 minute equivalent presentation of the assembled system, anticipated panellist questions with evidence pointers, and a self-assessment of your Q&A performance, revised after rehearsal (c22-c24).

## Assessment rubric

| Criterion | Weight | Pass evidence |
|---|---:|---|
| System coherence | 20% | Charter, logframe, ToC, PIRS, protocols and packs tell one consistent story. |
| Results and evidence accuracy | 20% | Canonical results, levels and numbers are correct; no activity is posed as an outcome. |
| Analysis quality and limitations | 15% | Analyses are reproducible, with denominators and design limits stated. |
| Accountability and safeguarding | 15% | The AAP loop closes; category 5 is handled as referral; boundaries are respected. |
| Digital and data governance | 10% | Pipeline, ownership, protection and automation guardrails are explicit. |
| Learning and adaptation | 10% | Decision logs show evidence changing practice. |
| Defence performance and Q&A | 10% | Answers are grounded in the submitted artefacts; unknowns are honest. |

**Pass rule:** 70 percent overall AND no critical failure. Critical failures are: a causal claim exceeding the design; a percentage without a denominator or defined population; an activity presented as an outcome; category 5 referrals counted as closed; MEAL staff investigating safeguarding allegations; or a version-sensitive claim presented as verified without an UNVERIFIED marking.

## Reviewer questions

- Walk the panel through one result from charter decision to community feedback. Where does the loop close?
- What does the DiD estimate of KES 1,510.69 support, and what would you refuse to claim from it?
- How does the system hear from women and mobile households under-represented in conservancy committees?
- Which claims in your pack are version-sensitive, and how are they marked?
- How do you know the dashboard is used, and what would you retire if it were not?
- What evidence would cause you to revise the Theory of Change or the PIRS?

## Submission checklist

- [ ] All five submissions are complete and versioned.
- [ ] All six datasets are used at their correct grains with limitations stated.
- [ ] Canonical results and numbers match this brief exactly.
- [ ] Every percentage has a numerator, denominator and population.
- [ ] UNVERIFIED marks appear on all version-sensitive claims.
- [ ] Category 5 records are reported as referred, never closed.
- [ ] The defence presentation outline and revised Q&A self-assessment are attached.
- [ ] Version, author and review date are recorded.

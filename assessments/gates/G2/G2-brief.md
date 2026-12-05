# G2: Practitioner Core Gate

## Purpose

Demonstrate that you can build the practitioner core of a MEAL system for MMT Programme A: registered indicators, a MEAL plan and budget, a sampling plan, qualitative and digital data collection, and a data protection protocol. G2 assesses chapters c05 to c10 as one connected operating system, not six isolated artefacts. It is a performance assessment, not a recall quiz.

## Scenario facts

MMT is a fictional Kenyan NGO with HQ in Nairobi and field offices in Marsabit and Lodwar, 64 staff and three grants. Programme A is Rangelands and Conservancy Livelihoods in Marsabit and Laikipia. Its simulation grant is EUR 2.4 million for 2026-2029, with a MEAL budget ceiling of 7 percent, equivalent to EUR 168,000. Programme A works with community conservancies, seasonal grazing plans, scout-based ecological monitoring and livestock value chains. The scenario includes 40 percent of target areas with unreliable connectivity, two donor audits due across the organisation, politically sensitive county relationships and low female representation in conservancy committees. Programme B reports a quarterly WASH dashboard within 15 calendar days of quarter-end, and Programme C reports six-month progress on 30 June and 31 December; all invented reporting schedules are PROVISIONAL simulation assumptions.

Canonical dataset facts for this level:

| Dataset | Simulation facts |
|---|---|
| hh_panel.csv | 800 rows, 400 households, 2 rounds, 200 per treatment x round cell; the frame convention for the household survey. |
| wash_sensors.csv | 1,260 rows, 14 boreholes x 90 days from 1 July 2026; quality_flag pass, review or fail (1,148 pass, 83 review, 29 fail). |
| cfm_log.csv | 340 records across categories 1 to 5; the 42 category 5 records all have status referred with no closed date. A referral is not a closure. |
| fgd_transcripts/ | Exactly 6 synthetic transcripts: 3 English and 3 Swahili. |

## Required submissions

1. **Indicator registration sheet (PIRS):** one row per canonical Programme A result, with defined unit, numerator, denominator, baseline, target, data source, frequency, owner and disaggregation. Flag which indicators are leading versus lagging, and identify one Goodhart risk per output with a counter-check.
2. **MEAL plan and budget:** information needs mapped to decisions, data flow with owners, roles and responsibilities, routine versus periodic activities, a reporting calendar across the three grants, and a costed budget that stays within the EUR 168,000 ceiling.
3. **Sampling plan:** for the Outcome 2 perception survey, using the hh_panel frame convention (400 households, 2 rounds, 200 per treatment x round cell) as the simulation frame: a stated probability design, sample size reasoning including precision and design effect, frame and bias risks, and a route to reach mobile and remote households in low-connectivity areas.
4. **Qualitative and digital collection pack:** a moderator guide with open questions and probes plus safe group composition for women, mobile herders and committee members, referencing the 6 synthetic transcripts (3 English, 3 Swahili); and a form specification with identifiers, skip logic, constraints, a low-connectivity offline workflow with paper fallback, and a quality flag review workflow aligned to wash_sensors.
5. **Data protection protocol:** a data map across the three grants, consent language per collection type, minimisation rules, an access control matrix, a retention schedule with deletion records, CFM category 5 handling with the safeguarding referral boundary, and a breach response plan. Kenya DPA 2019 and GDPR specifics must be marked UNVERIFIED with a note to verify current law at use time.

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

## Assessment rubric

| Criterion | Weight | Pass evidence |
|---|---:|---|
| Indicator registration quality | 20% | Every canonical result has unit, numerator, denominator, baseline, target, source, frequency, owner and disaggregation, with Goodhart risks named. |
| MEAL plan and budget coherence | 20% | Decisions drive activities and data flow; the calendar covers all three grants; the budget stays within EUR 168,000 with assumptions labelled. |
| Sampling rigour | 20% | Design, frame and sample size reasoning are explicit; precision and design effect are discussed; bias and reach of mobile households are addressed. |
| Qualitative and digital collection quality | 20% | The guide, composition plan, form logic, low-connectivity workflow and flag review workflow are workable and mutually consistent. |
| Data protection and safeguarding | 15% | Consent, minimisation, access, retention, category 5 referral boundary and breach plan are present; legal specifics are marked UNVERIFIED. |
| Communication and auditability | 5% | Artefacts are clear, traceable and usable by a reviewer without verbal explanation. |

**Pass rule:** 70 percent overall AND no critical failure. Critical failures are: activity-as-outcome errors in the indicator sheet (activity_as_outcome); any percentage reported without denominator or defined population (percentage_without_denominator); a budget exceeding the 7 percent ceiling (budget_over_ceiling); a non-probability sample presented as representative without justification (unjustified_nonprobability_sample); any collection designed without consent arrangements (consent_missing_for_collection); MEAL staff investigating safeguarding allegations (meal_investigates_safeguarding); or category 5 referrals recorded as closed (category5_marked_closed).

## Reviewer questions

- Which indicator is most exposed to Goodhart effects, and which quality check counters that risk?
- How does the sampling plan reach mobile households and women who are under-represented in formal committees?
- If the draft MEAL budget exceeds EUR 168,000, what would you cut, and which decision would lose evidence?
- How does the flag review workflow protect the 15-day Programme B dashboard deadline, and which parts of that plan are PROVISIONAL?
- What happens in the moment a category 5 disclosure arrives, and who may ever see the narrative?
- Which UNVERIFIED claims would you verify first before implementation, and where would you record them?

## Submission checklist

- [ ] All five artefacts are submitted.
- [ ] Every percentage has a numerator, denominator and defined population.
- [ ] The budget table sums within the EUR 168,000 ceiling and labels invented figures as simulation assumptions.
- [ ] The sampling plan states design, frame, size reasoning and limitations.
- [ ] The collection pack includes safe composition, consent, skip logic, constraints and offline routes.
- [ ] The protection protocol includes access, retention, category 5 handling, the referral boundary and breach steps.
- [ ] Kenya DPA 2019 and GDPR claims are marked UNVERIFIED with a check-at-use-time note.
- [ ] Version, author and review date are recorded.

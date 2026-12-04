# Worked Examples

Eight worked examples use the committed synthetic Project TUMAINI datasets. Each example shows the decision question, method, calculation or completed artefact, interpretation and mistakes to avoid.

All figures are training results from the repository's CSV files. They are not estimates about real communities or evidence about a real humanitarian response. The raw files must remain unchanged. Any cleaning must be performed in a separate analysis copy with a documented log.

## WE-1: From decision question to indicator

**Context (Day 06).** The programme team asks: are households recorded as displaced represented among households reporting receipt of assistance?

**Data used.** `household_baseline.csv` contains 180 training household records, with 60 records in each of Maji A, Kijani B and Riverbend C. `post_distribution_monitoring_raw.csv` contains 123 rows, including exact duplicate submissions. The de-duplicated reference extract contains 120 unique submission IDs.

**Steps.**

1. State the decision question precisely: among unique households in the PDM extract that report receiving assistance, what proportion are recorded as displaced in the baseline register?
2. Remove exact duplicate submission IDs in a working copy and preserve the raw export.
3. Join PDM to the baseline using `household_id`. Investigate unmatched IDs rather than silently dropping them.
4. Define the unit as a unique household, not a PDM submission. A household may have more than one distinct PDM submission.
5. Calculate the measure using baseline displacement status for the unique households with at least one PDM submission reporting assistance receipt.

| Field | Definition |
|---|---|
| Indicator name | Share of PDM-sampled assisted households recorded as displaced at baseline |
| Numerator | 43 unique PDM-sampled household IDs with received_assistance = Yes and displaced_household = Yes in the baseline |
| Denominator | 81 unique PDM-sampled household IDs with received_assistance = Yes and a matching baseline record |
| Calculation | 43 / 81 x 100 |
| Result | 53.1 percent |
| Unit | Percentage of unique households in this PDM extract |
| Source | PDM reference extract joined to household baseline |
| Frequency | Per PDM round |
| Disaggregation | Community and female-headed household, only after community and household ID checks |
| Limitation | This is a sample profile, not a population reach estimate. It does not establish what proportion of all 600 targeted households received assistance. |

**Interpretation.** In this synthetic extract, 43 of 81 unique PDM-sampled households that report receiving assistance are recorded as displaced in the baseline. This describes the PDM sample only. It cannot establish equitable coverage of the full eligible caseload without a verified registration and distribution denominator and a defensible sampling design.

**Mistakes to avoid.** Counting PDM submissions as unique households; using all 123 raw rows; treating the PDM sample as the full 600-household caseload; ignoring mismatches between baseline and PDM community values.

## WE-2: Duplicate detection and the cleaning rule

**Context (Day 11).** The raw PDM export contains repeated submission IDs after an offline collection exercise.

**Verified profile.**

- Raw rows: 123.
- Unique submission IDs: 120.
- Submission IDs appearing twice: TUM-PDM-0015, TUM-PDM-0038 and TUM-PDM-0089.
- Each repeated pair is identical across all fields.
- Extra duplicate rows: 3, equal to 2.4 percent of the 123 raw rows.

**Steps.**

1. Group records by `submission_id`.
2. Compare every field for each repeated ID. All three repeated pairs are exact matches.
3. Retain one canonical record for each exact pair in a separate cleaned copy. The CSV does not contain a submission-created timestamp, so do not claim that the retained row is the earliest submission.
4. Record the source file, submission ID, original row numbers, comparison outcome, action, reviewer and date in the cleaning log.
5. Preserve the raw file unchanged and report the raw and de-duplicated row counts.

| submission_id | Finding | Action in working copy | Evidence |
|---|---|---|---|
| TUM-PDM-0015 | Two identical rows | Retain one canonical row and log one duplicate | All fields match |
| TUM-PDM-0038 | Two identical rows | Retain one canonical row and log one duplicate | All fields match |
| TUM-PDM-0089 | Two identical rows | Retain one canonical row and log one duplicate | All fields match |

**DQA report wording.** The raw PDM file contains 123 rows and 120 unique submission IDs. Three submission IDs have one additional identical row each. The three extra rows were removed from the analysis copy under a documented exact-match rule. The raw file was preserved. The source extract has no submission-created timestamp, so the report does not claim which copy was submitted first. Compare the 120-row analysis copy with [the PDM DQA log](../tools/data/post_distribution_monitoring_dqa_log.csv) and [the DQA notes](../tools/data/POST_DISTRIBUTION_MONITORING_DQA_NOTES.md). The copy includes provisional and unresolved items; it is not a fully validated truth set.

**Mistakes to avoid.** Deleting rows in the raw file; deduplicating on household_id alone; assuming different submissions from the same household are duplicates; claiming a time order that the available fields cannot demonstrate.

## WE-3: Consistency check: one household, conflicting community values

**Context (Day 11).** After exact duplicate review, the data officer checks PDM household IDs against the baseline register.

**Verified profile.** After removing the three extra exact duplicate rows and mapping the single label variation `River Bend` to the approved label `Riverbend C` for comparison, 80 of 120 unique PDM submissions have a community value that differs from the baseline record for the same household ID. The same PDM household ID appears under more than one community value for 23 household IDs.

Two examples are:

| household_id | PDM community and household size values | Baseline registration value | What must be checked |
|---|---|---|---|
| TUM-BL-0120 | Maji A, size 3, on 2026-11-16; Riverbend C, size 6, on 2026-11-25 | Riverbend C, size 4 | Was there a documented household move, a household size change, an incorrect ID, or a wrong community entry? |
| TUM-BL-0104 | Maji A, size 5, on 2026-11-01; Kijani B, size 3, on 2026-11-20 | Kijani B, size 6 | Was there a documented household move, a household size change, an incorrect ID, or a wrong community entry? |

**Steps.**

1. Join the PDM analysis copy to the baseline by household ID.
2. Produce a mismatch list with submission ID, household ID, interview date, PDM community and baseline community.
3. Check whether there is an approved household movement or transfer record.
4. If the household moved, retain the historical value and record the movement with an effective date. Do not overwrite historical observations.
5. If the form captured the wrong community, correct only the analysis copy after source verification and document the evidence.
6. If household IDs are duplicated or ambiguous, escalate to the data owner and registration team. Do not resolve the identity question by guessing.

**Interpretation.** The 80 mismatches are a serious consistency signal in this synthetic dataset. They are not proof that every PDM community value is wrong: movement may explain some records. The 23 household IDs appearing under multiple PDM communities require individual investigation before community-level reporting is trusted.

**Mistakes to avoid.** Automatically replacing PDM community with baseline community; treating all different community values as duplicates; deleting valid follow-up interviews; aggregating geographically before resolving the mismatch.

## WE-4: PDM satisfaction analysis, with denominators

**Context (Day 12).** The programme manager requests a satisfaction summary by community.

**Method.** Start with the PDM reference extract, which contains 120 unique submission IDs. Include records where `received_assistance = Yes` and `overall_satisfaction` is a substantive response. Exclude records where assistance was not received, satisfaction is Not applicable, or satisfaction is blank. One record uses the label `River Bend`; its household ID matches the baseline community Riverbend C, so the analysis copy maps that label to Riverbend C and records the mapping in the cleaning log.

The resulting valid satisfaction sample is 110 PDM submissions. The categories are counts, not averaged ordinal scores.

| Community | Very satisfied | Satisfied | Neither | Dissatisfied | Very dissatisfied | Valid n | Satisfied or very satisfied |
|---|---:|---:|---:|---:|---:|---:|---:|
| Maji A | 9 | 16 | 6 | 5 | 1 | 37 | 25 / 37 (67.6%) |
| Kijani B | 5 | 13 | 10 | 4 | 3 | 35 | 18 / 35 (51.4%) |
| Riverbend C | 3 | 17 | 9 | 5 | 4 | 38 | 20 / 38 (52.6%) |
| Total | 17 | 46 | 25 | 14 | 8 | 110 | 63 / 110 (57.3%) |

**Finding.** In the valid PDM satisfaction responses, 63 of 110 submissions (57.3 percent) are satisfied or very satisfied. Maji A has 25 of 37 positive responses (67.6 percent), Kijani B has 18 of 35 (51.4 percent), and Riverbend C has 20 of 38 (52.6 percent).

**Interpretation.** Kijani B and Riverbend C have lower positive-response shares than Maji A in this extract. This is a descriptive difference only. The sample design and community assignment inconsistencies limit comparison. The data do not establish why the difference exists.

**Limitations.** The results are self-reported, are from one synthetic PDM round, and exclude non-receipt, Not applicable and missing satisfaction responses. The PDM community field has material inconsistencies against baseline records. Do not infer statistical significance or representativeness.

**Mistakes to avoid.** Averaging satisfaction categories without a justified scale model; omitting denominators; hiding missing responses; treating this sample as a population estimate; claiming that a separate feedback dataset explains the satisfaction difference without record-level linkage.

## WE-5: Feedback triage and response status

**Context (Day 14).** The community feedback log contains 65 synthetic records. The task is to check category consistency and report the status of feedback without exposing sensitive case details.

**Verified category counts.**

| Broad category | Records |
|---|---:|
| Suggestion | 12 |
| Other routine concern | 12 |
| Eligibility concern | 11 |
| Access barrier | 10 |
| Assistance timing | 7 |
| Service quality | 7 |
| Information request | 6 |
| Total | 65 |

**Verified status counts.**

| Status | Records | Reporting treatment |
|---|---:|---|
| Closed | 37 | Report as closed |
| Referred through approved pathway | 14 | Report separately as referred, not closed |
| In progress | 8 | Report as open |
| Pending response | 6 | Report as open |
| Total | 65 | |

**Steps.**

1. Confirm that each record has an approved broad category.
2. Check that no personal details or narrative case descriptions are added to the routine analysis.
3. Report status counts separately. A referral is not a closure.
4. For the 37 closed cases, date differences range from 1 to 6 calendar days, with a mean of 3.2 calendar days. This is a descriptive calculation, not proof of compliance with a service standard.
5. Compare response time with the organisation's approved local standard only after confirming when the clock starts, whether acknowledgement and resolution have separate standards, and which case types are included.
6. Turn recurring themes into programme actions with a named owner, due date and verification method.

**Interpretation.** Suggestions and other routine concerns are the largest category groups in this synthetic log. Ten records are classified as access barriers and seven as assistance timing. The 14 referred cases must remain distinct from the closed cases in reporting.

**Mistakes to avoid.** Treating a referral as closure; changing categories mid-response; publishing sensitive case details; applying a made-up 48-hour or seven-day response standard as if it were organisational policy; drawing conclusions about satisfaction from a separate dataset without a defensible linkage.

## WE-6: Field visit follow-up tracker

**Context (Days 13 to 15).** The field monitoring file contains 90 visits.

**Verified visit status.**

| Visit status | Records |
|---|---:|
| Completed | 28 |
| Completed with limitations | 26 |
| Not completed | 36 |
| Total | 90 |

There are 44 records with `action_required = Yes`.

**Steps.**

1. Filter visits where action is required.
2. Group visits by community and programme component. The file contains 30 visits per community.
3. Build a follow-up tracker with visit ID, issue summary, responsible role, due date, verification method and status.
4. Record a non-completed visit as a monitoring coverage gap. Do not report it as a completed observation.
5. Reconcile actions with the relevant programme evidence. Do not infer that feedback records and visit records describe the same event unless there is an authorised shared reference.
6. Show open follow-ups by community and age of the action.

**Interpretation.** Forty of the 90 visits were not completed or were completed with limitations (36 not completed and 26 with limitations; 62 combined). The correct total for these two categories is 62, or 68.9 percent. This is a material monitoring coverage and evidence-quality issue requiring explanation.

**Mistakes to avoid.** Counting a not-completed visit as a completed monitoring observation; closing an action without verification; linking feedback and visit records without a shared reference; omitting access and safety reasons for missed visits.

## WE-7: A three-panel dashboard that avoids false precision

**Context (Day 13).** The programme manager needs a short view of response performance.

**Panel 1: What monitoring evidence do we have?**
- Baseline register: 180 synthetic household records, 60 per community.
- PDM: 120 unique submissions after exact duplicate review.
- Display the PDM sample size and a warning that community consistency checks remain unresolved.
- Do not calculate progress against the full target of 600 households from the 180-record baseline extract.

**Panel 2: What do respondents report?**
- Positive satisfaction responses: 63 of 110 valid responses (57.3 percent).
- Show each community's numerator and denominator.
- Include the exclusion rule and community mapping note.
- Label findings as descriptive and sample-based.

**Panel 3: Are field monitoring and feedback being followed up?**
- Field visits: 28 completed, 26 completed with limitations and 36 not completed.
- Action required: 44 of 90 visits.
- Feedback: 37 closed, 14 referred, 8 in progress and 6 pending response. Keep referral separate from closure.

Footer: data as-of date, source filenames, data quality status, indicator definitions and key limitations.

**Mistakes to avoid.** Presenting PDM sample results as coverage of the full 600-household target; omitting denominators; combining referred cases with closed cases; hiding unresolved community mismatches; using red/green traffic lights without defined thresholds.

## WE-8: One evaluation matrix row, fully completed

**Context (Day 16).** The team selects effectiveness as a criterion.

| Matrix field | Completed entry |
|---|---|
| Criterion | Effectiveness |
| Evaluation question | To what extent did the response deliver the planned assistance to eligible households within the approved 12-week period? |
| Evidence sources | Approved beneficiary register, distribution or transfer records, PDM data, partner delivery records and monitoring reports |
| Methods | Document review, register reconciliation, PDM analysis and interviews with relevant stakeholders |
| Analysis | Reconcile planned and delivered assistance; analyse timeliness and result differences by verified community; explain missing and excluded records |
| Judgment standard | Approved logframe targets, eligibility criteria, transfer schedule and documented amendments |
| Limitations | PDM is a sample and does not establish coverage of all eligible households. Community consistency issues must be resolved before geographic comparisons. |
| Ethical note | Use aggregate reporting and restrict access to individual-level operational records |

**Mistakes to avoid.** Asking the PDM sample to prove full target coverage; making impact claims without a design that supports attribution or contribution; treating the six OECD DAC criteria as a fixed checklist rather than context-sensitive evaluative lenses.

## Using these examples in the course website

When the interactive course website is deployed, it should reproduce WE-2, WE-4 and WE-5 as guided data exercises using the same committed CSV files. The website should show the source, denominator, filtering rule and limitations alongside every computed result. Facilitators may release model answers after peer review.

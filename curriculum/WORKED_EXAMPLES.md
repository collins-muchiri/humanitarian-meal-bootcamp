# Worked Examples

Eight fully worked examples using the actual TUMAINI datasets. Each example shows the thinking steps, the completed artifact, and the mistakes to avoid. Facilitators can run each one as a 20 to 40 minute studio; participants can redo them self-paced on the website data lab.

All figures below are from the synthetic TUMAINI datasets or clearly marked as illustrative. Nothing here is real beneficiary data.

## WE-1: From decision question to indicator

**Context (Day 06).** The programme team asks: are we actually reaching displaced households with cash assistance? That decision needs an indicator, not a gut feeling.

**Steps.**

1. Phrase the decision question precisely: what share of households receiving assistance are displaced households?
2. Locate the data: household_baseline.csv carries the displaced_household field (Yes or No) for all 179 registered households; the PDM form confirms receipt via received_assistance.
3. Define the indicator: percentage of assisted households that are displaced.
4. Write the reference sheet:

| Field | Definition |
|---|---|
| Indicator name | Share of assisted households that are displaced |
| Numerator | Count of PDM submissions where received_assistance = Yes and displaced_household = Yes |
| Denominator | Count of PDM submissions where received_assistance = Yes (exclude missing) |
| Unit | Percentage |
| Source | Post-distribution monitoring, merged with baseline registration |
| Frequency | Once per PDM round |
| Baseline and target | Illustrative: baseline 0 percent before distribution; target: displaced households are represented in proportion to their share of the registered caseload |
| Disaggregation | Community (Maji A, Kijani B, Riverbend C), female-headed household |

**Mistakes to avoid.** Using the full PDM file (with duplicates) as the denominator; forgetting that received_assistance = No rows must be excluded; claiming reach when the sample is not representative of all assisted households.

## WE-2: Duplicate detection and the cleaning rule

**Context (Day 11).** The raw PDM export is open. The data management officer suspects duplicates after offline re-synchronisation.

**Steps.**

1. Sort or group by submission_id. Three IDs appear twice: TUM-PDM-0015, TUM-PDM-0038, TUM-PDM-0089. In each case the duplicated rows are identical in every field, which indicates a re-synchronisation echo rather than two different interviews.
2. Apply the decision guide rule: for exact duplicates, keep the earliest record and flag the later one; never merge records belonging to different households.
3. Write the cleaning log entry (one row per removed duplicate):

| submission_id | Action | Rule applied | Justification | Approved by | Date |
|---|---|---|---|---|---|
| TUM-PDM-0015 | Removed exact duplicate (keep first occurrence) | Keep earliest on exact match | Rows identical across all fields; offline sync echo | MEAL Coordinator | (fill in) |
| TUM-PDM-0038 | Removed exact duplicate (keep first occurrence) | Keep earliest on exact match | Same as above | MEAL Coordinator | (fill in) |
| TUM-PDM-0089 | Removed exact duplicate (keep first occurrence) | Keep earliest on exact match | Same as above | MEAL Coordinator | (fill in) |

4. Produce the DQA report line: uniqueness check found 3 exact duplicate pairs (2.5 percent of 122 raw records); removed under documented rule; raw file preserved unchanged.

**Mistakes to avoid.** Deleting rows without a log entry; deduplicating in the raw file itself; treating near-duplicates (same household, different answers) as exact duplicates.

## WE-3: Consistency check: one household, two stories

**Context (Day 11).** Uniqueness is fixed, but consistency checking finds something subtler.

**Steps.**

1. Group by household_id. Two IDs produce conflicting attribute profiles:

| household_id | Community values seen | Household size values seen | Plausible explanation |
|---|---|---|---|
| TUM-BL-0120 | Maji A (2026-11-16) and Riverbend C (2026-11-25) | 3 and 6 | Household moved between communities, or form captured the wrong household, or two households share an ID |
| TUM-BL-0104 | Maji A (2026-11-01) and Kijani B (2026-11-20) | 5 and 3 | Same possible causes |

2. Decide the action: do not silently overwrite. Check the registration list and the interview date sequence; if the household genuinely moved, record the move and keep the later interview as authoritative for monitoring; if two different households share an ID, escalate to the data management officer for ID correction at source.
3. Document: either way, the log records the investigation, not just the outcome.

**Mistakes to avoid.** Overwriting community values to match the latest record without checking; treating this as a duplicate and deleting a legitimate second interview.

## WE-4: PDM satisfaction analysis, honestly stated

**Context (Day 12).** The team needs a satisfaction readout for the management note.

**Steps.**

1. Restrict to valid rows: exclude received_assistance = No and overall_satisfaction = Not applicable from the satisfaction denominator, and say so in the note.
2. Produce the crosstab (counts, then percentages with the denominator stated):

| Community | Very satisfied | Satisfied | Neither | Dissatisfied | Very dissatisfied | Valid n |
|---|---|---|---|---|---|---|
| Maji A | (compute from clean file) | | | | | |
| Kijani B | | | | | | |
| Riverbend C | | | | | | |

3. Write the finding as a statement of fact: among the 62 valid responses in this round (illustrative), X percent rated overall satisfaction as satisfied or very satisfied.
4. Add the interpretation separately: the dissatisfied cluster in Kijani B coincides with assistance timing complaints in the feedback log; this suggests a delivery scheduling issue rather than a transfer value problem, but the evidence is suggestive, not conclusive.
5. State limitations: single-round self-reported satisfaction; Not applicable handling; non-response pattern unknown.

**Mistakes to avoid.** Averaging ordinal satisfaction scores as if they were interval data without justification; presenting percentages without denominators; hiding the Kijani B dip because the overall number looks fine.

## WE-5: Feedback triage into the approved categories

**Context (Day 14).** Sixty-four cases sit in community_feedback_log.csv. The SOP requires classification into the approved broad categories: access barrier, assistance timing, service quality, suggestion, other routine concern, information request, eligibility concern.

**Steps.**

1. Classify each case by broad_category and check nothing falls outside the approved list; anything unclassifiable becomes a category review action, not a free-text expansion.
2. Compute the pattern (illustrative counts to be recomputed from the file): access barrier and assistance timing dominate.
3. Compute response performance: cases with a date_closed minus date_received; compare against the local service standard (illustrative standard: acknowledge within 48 hours, close routine cases within 7 days).
4. Route check: cases with status referred through approved pathway and empty date_closed must stay out of closure statistics; they are pending authorised handling, and their volume is reported as a count only.
5. Turn it into an action for the Day 15 review: if access barrier cases cluster in Riverbend C, the action is a distribution point review with the field coordinator, owned and dated.

**Mistakes to avoid.** Renaming categories mid-response (breaks trend analysis); counting referred cases as closed; writing case narratives into the dashboard.

## WE-6: Field visit follow-up tracker

**Context (Day 13 to 15).** field_monitoring_visits.csv holds 89 visit records with issues_observed_count and action_required flags.

**Steps.**

1. Filter visits where action_required = Yes; group by community and programme_component (cash assistance, WASH support, community engagement).
2. Cross-reference with the feedback log: do visit-observed issues and complaint categories point at the same communities? Agreement strengthens the finding; disagreement triggers investigation (DG-08).
3. Build the follow-up tracker: visit_id, issue summary, owner, due date, verification method, status. Any visit with repeated issues across two rounds gets an escalated follow-up, per the decision guide.
4. Feed one line into the dashboard: open follow-ups by community, with the oldest open item flagged.

**Mistakes to avoid.** Tracking follow-ups in email; closing actions without a verification method; visit reports that describe issues but never name an owner.

## WE-7: A three-panel dashboard that passes the two-minute test

**Context (Day 13).** The manager will look for 30 seconds. Design for that.

**Panel 1: Are we reaching people?** Assisted share of the 600 registered households, by community, against plan. One stacked bar or three number tiles.
**Panel 2: How is it working?** Satisfaction (valid responses only) by community as three donut charts, with the denominator printed next to each; plus on-time assistance rate trend.
**Panel 3: Are we listening?** Feedback received versus closed by week; referred-case count shown separately and never merged into closed counts; oldest open access-barrier case age.

Footer strip: data as-of date, DQA status flag (pass or issues outstanding), definitions one-click away.

**Mistakes to avoid.** Panels without units or denominators; merging referred cases into closure rates; putting satisfaction next to nothing actionable.

## WE-8: One evaluation matrix row, fully completed

**Context (Day 16).** The team selects effectiveness as a criterion. Here is what one honest, answerable row looks like:

| Matrix field | Completed entry |
|---|---|
| Criterion | Effectiveness |
| Evaluation question | Did the response deliver cash assistance to the planned 600 eligible households within the planned 12 weeks? |
| Evidence sources | Distribution records; PDM receipt data; partner delivery reports |
| Methods | Document review plus PDM-based receipt verification |
| Analysis | Receipt rate overall and by community; delivery timing against plan |
| Judgment standard | Effectiveness judged against the planned caseload and timeline in the logframe |
| Limitations | PDM sample represents assisted households, not the full eligible list; excluded-household reach assessed separately under relevance |
| Ethical note | No personal identifiers in the report; aggregate reporting only |

**Mistakes to avoid.** Questions the design cannot answer (impact claims without a comparison group); criteria chosen for fashion rather than the decision at stake; limitation lines copied boilerplate.

## Using these examples on the website

The data lab reproduces WE-2, WE-4 and WE-5 as interactive exercises with the same records, so what participants practise online matches the classroom studio exactly. The worked examples are also the model answers facilitators can release after peer review on the matching days.

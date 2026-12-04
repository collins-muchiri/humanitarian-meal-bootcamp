# Decision Guides

These guides turn the curriculum into a decision-making handbook. Each guide answers one judgement call a MEAL officer faces in a live response. Use them during the daily simulations, keep them at hand during real deployments, and practise them on the interactive website decision tools page.

How to use each guide:

- Bring the inputs listed before deciding.
- Follow the decision rule; where a rule of thumb is given, adapt thresholds to your context and record the adaptation.
- Stop and escalate conditions override everything else.
- Record the decision in the stated deliverable so the audit trail survives staff turnover.

## DG-01: Choosing an assessment or monitoring method

**Decision question:** which method will answer this question credibly within the resources available?

| Question type | Candidate methods | What you can claim | Key risk |
|---|---|---|---|
| How many? What share? | Structured household survey | Prevalence and rates for the sampled frame | Weak sample frame; small cells |
| Why? Through what mechanism? | FGDs, KIIs, observation | Explanations and mechanisms, not rates | Posing qual findings as percentages |
| Is it happening as planned? | Field visits, spot checks, partner reports | Verified facts about specific events | Visits only to accessible sites |
| Are people satisfied and safe? | PDM interviews plus feedback analysis | Perceived receipt, use and satisfaction | Satisfaction without safety questions |
| What changed over time? | Baseline versus endline or rounds comparison | Direction and size of change, with limits | Attribution overreach |

**Decision rule:** rates require representative samples; explanations require qualitative methods; when the answer will change programme direction, use both and triangulate.

**Stop and escalate:** no defensible sample frame exists; the topic is sensitive; access or safety prevents collection. Record the constraint in the assessment plan.

**Record in:** assessment plan (Day 03) and MEAL plan (Day 07).

## DG-02: Sample size and composition

**Decision question:** how many respondents, from where, in which groups?

**Rules of thumb for teaching and planning (adapt to context and state the adaptation):**

- For community-level percentages, treat around 30 respondents per community as a practical floor and report precision honestly.
- Disaggregated percentages need roughly 20 to 25 respondents per cell to be meaningful; smaller cells are reported as indicative only.
- Qualitative depth: 3 to 4 FGDs of 6 to 10 participants, or 8 to 12 KIIs, per major perspective; stop near saturation.
- Always include the least accessible group deliberately; convenience samples systematically miss them.

**Trade-off order when resources shrink:** protect coverage of the most excluded group, then core outcome indicators, then frequency, then optional modules.

**Stop and escalate:** the required comparison cannot be made with any feasible sample; say so in the plan and adjust the question instead of the honesty.

**Record in:** assessment plan and evaluation methodology.

## DG-03: Indicator selection and definition

**Decision question:** does this indicator deserve a place in the register?

**Checklist:**

1. Attribution: would a change plausibly reflect the project's action?
2. Source: does a named dataset or process feed it at the stated frequency?
3. Definition: are numerator, denominator, unit and exclusions written?
4. Safety: can it be collected without unnecessary sensitive data?
5. Disaggregation: are the planned breakdowns safe and meaningful?
6. Target: is a baseline and target stated with a date?
7. Use: is there a named decision that consumes this indicator?

**Common failures:** denominator drift between rounds; numerator creep (counts moving between categories); indicators nobody consumes.

**Record in:** indicator register and reference sheets (Day 06).

## DG-04: Data repair or re-collect

**Decision question:** after a DQA finding, do we correct, re-collect or flag?

**Decision tree:**

1. Is the error systematic (a whole column or device batch) or isolated?
2. Can it be corrected from source documents or the reference dataset without guessing?
3. Does the corrected value change a decision-relevant result?
4. Is re-collection feasible within the decision deadline?

**Rules:**

- Preserve the raw file always; corrections live in the clean copy with a log entry.
- Exact duplicates: keep the earliest complete record; never merge records belonging to different households.
- Invalid values become missing unless a source document confirms the true value.
- If a correction would change a decision-relevant value and cannot be verified, report the range or flag it, and say so in the report.

**Record in:** cleaning log and DQA report (Day 11). Practice case: the three duplicate submissions in post_distribution_monitoring_raw.csv.

## DG-05: Feedback and complaint routing

**Decision question:** what kind of case is this and where does it go?

**Decision tree:**

1. Is anyone at risk of harm, or is this a safeguarding or protection concern? Route to the authorised referral pathway immediately. Stop routine questioning; do not investigate; share minimum information with the authorised focal point; never enter it in routine trackers.
2. Is it an eligibility dispute? Log it and refer to the selection criteria owner; do not redefine criteria in the field.
3. Is it a service complaint (access, timing, quality)? Log with broad category, priority and owner; acknowledge within the local service standard.
4. Is it an information request or suggestion? Log and respond through the announced channels.

**Urgency guide:** high when harm is possible or many people are affected; medium when service quality suffers for one group; low for information requests.

**Never:** names or narratives in dashboards; promises of absolute confidentiality; retaliation against complainants.

**Record in:** feedback register (Day 14) with case reference only.

## DG-06: PDM timing and scope

**Decision question:** when do we run PDM and what must it cover?

**Rules of thumb:**

- Run the first round 2 to 4 weeks after distribution: late enough to observe use, early enough to correct the next round.
- Sample at least 10 to 15 percent of assisted households, stratified by community and displacement status.
- Always include receipt, use, safety and feedback questions; adequacy questions only where the transfer design expects judgement.
- After access incidents or quality complaints, run a rapid focused round on the affected communities.

**Record in:** MEAL plan (Day 07).

## DG-07: Analysis method selection and safe disaggregation

**Decision question:** what analysis serves the decision without overreach?

**Rules:**

- Operations questions get descriptive statistics with clear denominators.
- Equity questions get comparisons across groups, with cell sizes shown.
- Cells below about 20 cases: report as indicative or group categories; never disaggregate in ways that risk re-identifying people.
- Qualitative themes are reported with example excerpts from which identifiers have been removed.

**Stop and escalate:** an analysis would reveal an individual's situation; move that analysis to a restricted report.

**Record in:** analysis report (Day 12).

## DG-08: Field monitoring visit escalation

**Decision question:** what does this visit finding require right now?

**Escalate immediately:** protection or safeguarding concern; suspected fraud or diversion; access denial; safety incident; evidence of data tampering.

**Follow-up visit required:** the same issue type repeats; an action_required flag stays unresolved after two visits; beneficiary lists and distribution records disagree.

**Routine:** one-off observation issues go to the standard action tracker with owner and date.

**Record in:** visit report and action tracker (Days 10 to 15).

## DG-09: Adaptive management triggers and thresholds

**Decision question:** when do we stop monitoring and start adjusting?

**Trigger conditions (adapt to context):**

- A core indicator drifts more than about 15 percent from its trajectory for two consecutive rounds.
- One complaint category exceeds about 20 percent of volume for two weeks.
- An access barrier affects more than about 10 percent of the caseload.
- DQA flags appear in decision-critical indicators.

**Response ladder:** monitor closely, investigate, adjust delivery, adjust design, escalate to donors. Each rung requires the previous rung's evidence.

**Record in:** performance review and action tracker (Day 15).

## DG-10: Evaluation design selection

**Decision question:** what evaluation claim do users actually need, and what will we sacrifice under constraint?

**Method ladder under budget pressure:**

1. Mixed-method endline with baseline comparison and FGDs.
2. Endline plus qualitative depth on priority communities.
3. After-action review plus secondary analysis of monitoring data.

**Rule:** when descending the ladder, name explicitly what became unknowable and adjust the evaluation matrix, do not silently shrink the claims.

**Record in:** ToR and methodology (Days 16 to 17).

## DG-11: Information dissemination planning

**Decision question:** who needs what, when, in what form?

| Audience | Content priority | Channel and form | Frequency |
|---|---|---|---|
| Affected communities | What we heard, what we did, entitlements, feedback routes | Community meetings, posters, focal points, radio; local languages and accessible formats | At least monthly, and after every complaint trend |
| Field teams | Findings that change practice; data quality gaps | Briefings, one-page notes | Weekly |
| Management | Red flags, action status, risks | Dashboard plus interpretation note | Weekly or per review cycle |
| Donors | Performance against commitments, honest limitations | Formal reports | Per agreement |
| Partners | Shared indicators and case routing changes | Coordination meetings, shared trackers | Fortnightly |

**Rule:** the feedback-to-community loop is mandatory. A mechanism that never reports back loses trust and eventually loses reports.

**Record in:** engagement plan (Day 04) and learning brief (Day 19).

## DG-12: Incident inject response matrix

| Inject | First 30 minutes | Evidence to gather | Who to inform | Curriculum link |
|---|---|---|---|---|
| 1. Priorities shift to water | Re-read assessment questions and weighting | Baseline profile, recent FGD notes | MEAL coordinator, programme lead | Day 03 |
| 2. Area inaccessible | Map affected activities and alternatives | Access notes, partner availability | Field coordinator | Day 07 |
| 3. Connectivity fails | Switch to offline protocol | Device sync logs | Data management officer | Day 09 |
| 4. Complaints triple | Apply DG-05 triage | Feedback register extract | Accountability officer | Day 14 |
| 5. Duplicates found | Apply DG-04 | Raw exports, sync logs | Data management officer | Day 11 |
| 6. Budget cut 15 percent | Protect safeguarding and core outcomes first | MEAL plan cost lines | Project manager | Days 07, 15, 17 |
| 7. Quant and qual conflict | Draft triangulation memo | Both datasets, excerpts | MEAL coordinator | Days 12, 18 |
| 8. Protection concern disclosed | Stop, refer, minimum information | Referral record per authorised procedure | Safeguarding focal point | Days 10, 14 |

**Rule:** document the decision, the rationale and the owner every time. Never reward speed over safety or evidence quality.

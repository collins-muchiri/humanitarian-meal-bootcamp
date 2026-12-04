# Decision Guides

These guides translate MEAL doctrine into field judgement calls. Each guide states the decision, when you face it, the options with their trade-offs, a recommended default with thresholds, and what must be documented afterwards. Facilitators use them inside the daily missions; practitioners can lift them straight into a live response file. Interactive versions of selected guides live on the course website decision tools page.

## DG-01: Sample size for household surveys

**Decision:** how many households to interview for the baseline, PDM or endline.

**When you face it:** Day 03 assessment design; Day 17 evaluation sampling; any new round of PDM.

**Options and trade-offs:**

| Option | Strength | Cost or risk |
|---|---|---|
| Census of the 600 registered households | No sampling error; full coverage claims | Highest cost; fatigue; attrition over 12 weeks |
| Simple random sample from the household list | Unbiased; simple to defend | Needs a complete, current list |
| Stratified by community (Maji A, Kijani B, Riverbend C) | Community-level precision; supports equity questions | More design work; small strata produce unstable percentages |
| Purposive or convenience | Fast; useful for qualitative depth | Cannot support population claims; do not report as rates |

**Recommended default:** 95 percent confidence with a 5 to 7 percent margin of error, applying the finite population correction; a minimum of 30 to 35 households per community when community-level disaggregation is planned.

**Thresholds:** below 25 respondents per community, report community results as indicative only and say so. Below 70 percent response rate, analyse and report the non-response pattern before using any estimate.

**Document:** the sampling plan, the margin of error, the achieved response rate and any deviation from the plan.

**Practise where:** Day 03 studio; Day 17 simulation; DG calculator on the website decision tools page.

## DG-02: Indicator selection

**Decision:** which indicators enter the register and which stay out.

**When you face it:** Day 06; any donor or partner request to add indicators mid-response.

**Checklist before an indicator is accepted:**

1. It maps to a logframe level and a decision that consumes it.
2. It is measurable from a named source at the stated frequency.
3. It is ethical to collect (no unnecessary sensitive data).
4. It can disaggregate by community and, where relevant, by displaced, female-headed or disability status.
5. Numerator, denominator, unit, baseline and target are all defined.

**Recommended default:** cap the core register at 8 to 12 indicators for a 12-week response. Quality and accountability indicators (feedback awareness, satisfaction, safety of access) are not optional extras; at least two must be present.

**Thresholds:** an indicator with no source or no consumer is a vanity metric; reject or redesign. Adding indicators mid-response requires a MEAL plan change note.

**Document:** one reference sheet per indicator; a change note for any mid-response addition.

**Practise where:** Day 06 studio and indicator courtroom.

## DG-03: Data collection modality

**Decision:** paper, digital, remote or a combination.

**When you face it:** Days 08 and 09; any change in access or connectivity.

**Options and trade-offs:**

| Option | Strength | Cost or risk |
|---|---|---|
| KoboToolbox digital with offline workflow | Validation at entry; faster cleaning; audit trail | Needs devices, power and a tested form |
| Paper forms | No device dependency | Transcription errors; slower cleaning; no skip logic |
| Phone key informant interviews | Works where access fails | Weaker data; selection bias; consent harder to verify |

**Recommended default:** digital first with offline collection and controlled synchronisation; paper only as a contingency using the same record IDs; remote phone interviews when access fails, flagged as a method change in the analysis.

**Thresholds:** if connectivity is unreliable at more than 20 percent of sites, plan offline from the start. After a security incident, pause collection and follow the safety protocol before restarting.

**Document:** form test log, sync log, and any modality change with its justification.

**Practise where:** Day 09 offline drill; Inject 3.

## DG-04: Duplicate detection and handling

**Decision:** what counts as a duplicate and what happens to it.

**When you face it:** Day 11 DQA; every bulk import; every re-synchronisation event.

**Rules:**

- Exact duplicates (every field identical): keep the first occurrence, remove the later one, log each removal with rule, justification, approver and date.
- Same record ID with different content: treat as two records until investigated; never merge automatically.
- Same household appearing with different attributes (community, household size): investigate at source; correct or annotate, never silently overwrite.

**Thresholds:** a duplicate rate above 2 percent triggers enumerator retraining and a form review before the next round.

**Document:** the cleaning log entry per change and the DQA report section per defect type.

**Practise where:** Day 11 with the raw PDM file; worked examples WE-01 and WE-02; data lab duplicate hunt on the website.

## DG-05: Data quality assurance triggers

**Decision:** when a DQA must run, not just when it is convenient.

**When you face it:** before any report goes to management or a donor; after any bulk import, merge or re-synchronisation; whenever an indicator moves more than about 15 percent between rounds.

**Minimum checks:** completeness (missing fields), validity (values in range; dates real), consistency (cross-field logic; stable labels), uniqueness (duplicates), timeliness (interview dates within the round window).

**Recommended default:** monthly DQA on every active dataset, plus an event-triggered DQA after any bulk change.

**Thresholds:** any DQA finding on a decision-critical indicator is reported to management within one working day of discovery.

**Document:** DQA report per tools/templates/DQA_CHECKLIST.md.

**Practise where:** Day 11.

## DG-06: Feedback and complaint triage

**Decision:** how to classify and route each case in the feedback register.

**When you face it:** Day 14; any day the help desk, phone line or focal points bring cases.

**Triage matrix:**

| Category | Owner | Standard response |
|---|---|---|
| Access barrier | Field coordinator | Respond within 2 days; monitor weekly as a trend |
| Assistance timing | Field coordinator | Respond within 2 days; adjust schedule if clustered |
| Service quality | Programme lead | Respond within 3 days |
| Eligibility concern | Selection committee with documented criteria review | Respond within 5 days |
| Information request | MEAL or help desk | Respond within 3 days |
| Suggestion | MEAL, logged for learning | Acknowledge; feed into learning brief |
| Fraud signal | Compliance immediately | Do not alert the suspect; protect evidence |
| Protection or safeguarding concern | Safeguarding focal point, same day | Refer through the authorised pathway; never in routine trackers |

**Thresholds:** five or more similar cases in one week is a systemic issue: open an action tracker entry, do not just answer cases one by one.

**Document:** one register row per case with case reference only; referred cases keep status referred through approved pathway with follow-up required, and are never counted as closed.

**Practise where:** Day 14 with community_feedback_log.csv; triage trainer on the website.

## DG-07: Escalation for protection concerns

**Decision:** what to do the moment data collection surfaces a protection concern.

**When you face it:** any interview, any help desk case, any field visit observation.

**Steps:**

1. Pause routine questioning immediately; do not press for details.
2. Do not investigate; do not promise absolute confidentiality.
3. Provide safe, accurate information about the authorised referral pathway.
4. Record the minimum information the safeguarding policy requires; nothing more.
5. Notify the authorised focal point the same day.
6. Consider the safety of the person and of the enumerator before any follow-up.

**Never:** enter it in routine trackers or dashboards; let it become ordinary feedback data; let curiosity replace procedure.

**Document:** the referral record per the authorised procedure; the routine register may show only that a referral happened (status: referred through approved pathway).

**Practise where:** Day 10 deployment rehearsal; Day 14 Inject 8; escalation guide on the website decision tools page.

## DG-08: PDM frequency and scope

**Decision:** how often PDM runs and what each round covers.

**When you face it:** Day 07 MEAL planning; each distribution cycle.

**Recommended default:** one full PDM round 2 to 4 weeks after the first distribution; light spot-check rounds monthly; scope covers receipt, timeliness, adequacy, satisfaction, feedback channel awareness and safety of access.

**Thresholds:** a negative trend in satisfaction or a rising access barrier cluster triggers an extra focused round on the affected communities within two weeks.

**Document:** the PDM plan inside the MEAL plan; a per-round cleaning log; method notes for any change.

**Practise where:** Day 07 planning; Days 11 and 12 execution.

## DG-09: Adaptive management review

**Decision:** when to stop monitoring and start adjusting, and how.

**When you face it:** Day 15; any week the dashboard shows a red flag.

**Trigger conditions (adapt to context):** a core indicator drifts more than about 15 percent from its trajectory for two consecutive rounds; five or more clustered complaints on one issue; the same issue flagged by field visits twice; access failure lasting more than one week; a DQA finding on a decision-critical indicator.

**Response ladder:** monitor closely, investigate, adjust delivery, adjust design, escalate to donors. Each rung requires the previous rung's evidence.

**Steps:** verify data quality first; convene the review with the field coordinator and project manager roles present; choose the response; assign owner and deadline; record the expected effect so the next review can test it.

**Document:** performance review report and action tracker entries.

**Practise where:** Day 15; Inject 6.

## DG-10: Monitoring visit planning

**Decision:** which sites to visit, how often, and what a visit must produce.

**When you face it:** Day 10 deployment; the weekly calendar; after any visit that ends with action required.

**Recommended default:** every community receives at least one spot check per fortnight; sites whose last visit ended with action required are visited again first; pair visits with PDM rounds when logistics allow.

**Thresholds:** issues observed rising across two consecutive visits triggers a deep dive with the field coordinator. A visit that cannot be completed is recorded as not completed with the reason; a run of not-completed visits in one community is an access finding, not a scheduling footnote. In the TUMAINI visits file, 36 of 90 visits are not completed and 44 carry action required; both patterns deserve review, not silence.

**Document:** visit report, supervision checklist, follow-up tracker entries.

**Practise where:** Days 10 and 13; worked example WE-05.

## DG-11: Endline scope

**Decision:** what the endline must answer and what it may skip.

**When you face it:** Days 16 and 17.

**Recommended default:** the endline mirrors the baseline structure for comparability; scope is trimmed to the indicators that changed or are contested; a qualitative round explains why the numbers moved.

**Thresholds:** if the tool changed without a harmonisation table, do not claim comparability; say so in the limitations. Under budget pressure, protect the comparability core before any new question.

**Document:** endline plan, harmonisation table, the trade-off record of what became unknowable.

**Practise where:** Days 16 and 17; Inject 6 (budget reduction).

## DG-12: Reporting and dissemination

**Decision:** what goes to whom, in what form, and when.

**When you face it:** Days 13 and 19; every week in a live response.

**Matrix:**

| Audience | Content | Form | Rhythm |
|---|---|---|---|
| Project manager and field coordinator | Red flags, action status, risks | Dashboard plus one-page note | Weekly |
| Donor | Performance against commitments with honest limitations | Formal report | Monthly or per agreement |
| Affected communities | What we heard and what changed; entitlements; feedback routes | Sessions at distribution points, posters, focal points, radio | Monthly and after every complaint trend |
| Partners | Shared indicators; case routing changes | Coordination meetings, shared trackers | Fortnightly |
| Safeguarding matters | Only through the authorised channel | Restricted record | Per procedure |

**Rules:** every report states limitations and the DQA status. Referred cases appear as counts, never as narratives. The community loop is mandatory: what we heard, what we did.

**Document:** interpretation note, learning brief, dissemination log.

**Practise where:** Days 13 and 19.

## Using the guides

Each guide names the day where it is rehearsed. In live work, consult the guide before the decision, adapt thresholds to context, and record the adaptation. The guides are deliberately short: they are decision aids, not manuals. Where a guide meets organisational policy, policy wins.

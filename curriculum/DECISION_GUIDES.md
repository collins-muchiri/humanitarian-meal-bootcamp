# Decision Guides

Layer 3 of the curriculum guidebook. These guides convert MEAL doctrine into judgement calls the team can actually execute under time pressure. Each guide states the trigger (when the decision arises), the options with their consequences, the recommended default, the escalation rule, and the evidence to file. They are written for the field, not for the library.

How to use: find the guide that matches the situation, apply the default unless context overrides it, and record the decision in the named artefact. If context overrides the default, write down why; a decision that cannot be explained later was not made properly.

## DG-01: Choosing the assessment approach

Trigger: a decision needs evidence this week, but the full assessment will not finish for a month.

| If the decision is... | Then use... | Because... | Watch out... |
|---|---|---|---|
| Eligibility or targeting rules | Rapid assessment with purposive sampling plus key informant interviews | Speed matters more than precision; rules need directional evidence | Do not report rapid results as population estimates |
| Transfer value setting | Market monitoring plus minimum expenditure basket review | Prices move weekly; the basket is the benchmark | Price volatility after the shock can invalidate last week's basket |
| Programme design (what to deliver) | Mixed method: short household module plus focus groups with under-represented groups | Design needs both scale and explanation | Consultation fatigue; coordinate with other agencies |
| Coverage verification | PDM sample survey against the beneficiary list | Receipt must be measured, not assumed | List quality problems propagate into coverage claims |

Default: run the rapid layer within 5 days, flag what the full assessment must still answer, and keep both evidence streams in the same analysis plan so they can be merged later.

Escalate: if the decision is irreversible (for example, changing eligibility mid-distribution), require the full assessment layer before acting.

Evidence to file: decision question matrix entry; rapid assessment note; what the full assessment must still answer.

## DG-02: Setting the sample size

Trigger: planning the baseline, PDM or endline and the budget will not cover a census.

Defaults:

- For 600 target households (the TUMAINI caseload), a 95 percent confidence level, 7 percent margin of error and 50 percent expected response give a sample of about 148 households, roughly 50 per community with stratification by community.
- For PDM rounds on a 600-household caseload, 20 to 25 percent of assisted households (120 to 150) balances precision against field burden.
- For qualitative work: 3 to 4 focus groups per major perspective or 8 to 12 key informant interviews, until new interviews stop producing new themes.

| If the population is... | And precision needed is... | Then... |
|---|---|---|
| Under 200 households | Any | Consider census; the correction for finite populations makes samples barely smaller |
| 200 to 1000 | Directional only (plus or minus 10 percent) | 60 to 90 households, stratified |
| 200 to 1000 | Decision-grade (plus or minus 5 to 7 percent) | 120 to 200 households, stratified |
| Over 1000 | Decision-grade | Stratify and sample per stratum; never sample the easiest sites |

Escalate: if the funder demands precision the budget cannot buy, put the trade-off in writing to the decision maker before fieldwork starts, not in the report's limitations afterwards.

Evidence to file: sampling plan with the formula, inputs and resulting n; stratification table.

Worked example: WE-01 for indicator unit and denominator discipline. Use the sampling worksheet for the sample-size calculation.

## DG-03: Choosing collection modality

Trigger: fieldwork design on Day 08 and 09, or a change in conditions after deployment.

| If... | Then... | Because... |
|---|---|---|
| Connectivity is unreliable at some sites | Digital forms with offline capability | Sync later; do not lose structured data |
| Enumerators are new to devices | Digital with a paper backup and paired testing | Confidence fails at the worst moment; backups protect the round |
| Respondents cannot read | Interviewer-administered with icon-supported options | Self-completion silently excludes |
| Security prevents travel | Phone key informant interviews | Presence is not worth a life; remote collection with stated limitations |

Default: digital first with offline workflow, interviewer administered, tested on Day 09 before deployment.

Escalate: modality changes after deployment require a change note in the MEAL plan and a limitation statement in the affected analysis.

Evidence to file: form test log; modality change note.

## DG-04: When to run a data quality assessment

Trigger: any of the following.

- Before any report to management or a donor that uses field data.
- After any bulk import, merge or re-synchronisation.
- When an indicator moves more than 15 percent between rounds without a known operational cause.
- At minimum monthly on every active dataset.

The five checks, in order: completeness (are required fields populated), validity (are values in range, are dates real), consistency (do cross-field logics hold, are labels stable), uniqueness (are there duplicates), timeliness (do interview dates fall inside the round window).

Default: run the full checklist on the raw file first, log every finding, then clean a copy while preserving the raw file unchanged.

Escalate: a uniqueness or validity defect on a decision-critical indicator goes to the MEAL Coordinator the same day it is found.

Evidence to file: DQA report per tools/templates/DQA_CHECKLIST.md; cleaning log entries per change.

Worked examples: WE-03, WE-04.

## DG-05: Correcting defects without corrupting the record

Trigger: a defect is found during DQA and the team must decide what to do with it.

| Defect type | Default action | Never... |
|---|---|---|
| Exact duplicate submission (all fields identical) | If a trustworthy submission timestamp exists, apply the approved ordering rule and retain one canonical record. If no timestamp exists, retain one identical row without claiming it is earliest. Log the source row references and justification. | Delete silently; claim a time order not present in the source; deduplicate in the raw file |
| Same household ID, conflicting community or household size | Investigate at source; annotate or correct with approval | Merge automatically; pick the latest row arbitrarily |
| Invalid value (impossible date, size of 99) | Set to missing unless source evidence confirms a correction. A baseline cross-check may support a provisional value, but do not treat it as current without checking for change. | Guess; overwrite from memory; hide a provisional correction |
| Empty required field | Set to missing; record in completeness findings; fix the form if the pattern repeats | Fabricate a value from context |
| Label variant (River Bend versus Riverbend C) | Map to the canonical label with a documented rule | Treat as a separate community in analysis |

Default: every material correction gets a cleaning log entry with rule, justification, approver and date.

Escalate: if a correction would change a headline number, the MEAL Coordinator approves it in writing before the report is issued.

Evidence to file: cleaning log; DQA report.

Worked examples: WE-03, WE-04, WE-05.

## DG-06: Feedback triage and escalation

Trigger: any case enters the feedback register, or a disclosure surfaces during data collection.

Triage rules:

| Case type | Route | Clock | Record... |
|---|---|---|---|
| Information request | Answer through the announced channel | 3 working days | Category, response date |
| Service complaint (staff behaviour, quality) | Programme lead; acknowledge to complainant where safe | 3 working days | Case reference, category, action, closure date |
| Access or eligibility complaint | Field coordinator; check against written criteria | 5 working days | Case reference, criteria review result |
| Fraud signal | Compliance immediately | Same day | Flag only; do not alert the suspect |
| Protection or safeguarding concern | Authorised referral pathway via the safeguarding focal point | Same day | Stop routine questioning; minimum information only; never in routine trackers or dashboards |

The safeguarding steps, in order: stop routine questioning; do not investigate; do not promise absolute confidentiality; explain limits and the referral pathway; notify the focal point the same day; record only what the policy requires. MEAL staff identify and refer; they never investigate.

Default: referred cases keep the status referred through approved pathway with follow-up required, and are never counted as closed.

Escalate: five or more similar cases in one week is a systemic issue; open an action tracker entry, do not just answer them one by one.

Evidence to file: feedback register entries with case reference only; referral record per the authorised procedure.

Worked example: WE-05.

## DG-07: PDM scheduling after a distribution

Trigger: a distribution event completes (or fails to complete).

Defaults:

- First PDM round 2 to 4 weeks after the first distribution: late enough for use patterns to form, early enough to correct the next round.
- Light spot-check rounds monthly between full rounds.
- Scope every round: receipt, timeliness, adequacy, satisfaction, feedback channel awareness, safety of access. The six fields exist because each one triggers a different management decision.

| If... | Then... |
|---|---|
| Distribution slips more than two weeks | Move PDM with it; the clock runs from actual receipt, not plan |
| Access to one community fails | Substitute phone round for that community and note the method change |
| Adequacy scores collapse | Do not wait for the next full round; run a focused adequacy module within 10 days |

Escalate: satisfaction or safety results below the acceptable threshold go to management within 48 hours of cleaning, with the limitation statement attached.

Evidence to file: PDM plan entry; per-round cleaning log; method change notes.

## DG-08: Adapting monitoring when access fails

Trigger: Inject 2 in the simulation; any real access denial.

| If access fails for... | Then... | Record... |
|---|---|---|
| Up to 1 week | Shift visits, keep data collection remote where safe | Changed dates in the calendar |
| 1 to 3 weeks | Switch that community to phone key informants; sample from the reachable share | Method change note; coverage limit in the next report |
| Over 3 weeks | Trigger DG-09; the monitoring plan itself needs redesign | Redesign decision with rationale |

Default: the plan degrades, it does not stop. Never present remote-only coverage as field-verified coverage.

Escalate: three consecutive missed rounds for any community is a programme risk, not a data inconvenience; raise it to the project manager.

Evidence to file: monitoring calendar changes; method change notes.

## DG-09: When to adapt the programme response

Trigger: any red flag from the dashboard or the field.

Response ladder, in order. Each step requires the previous step's evidence:

1. Monitor closely: confirm the signal with a second data source before treating it as real.
2. Investigate: commission the specific evidence that separates candidate explanations (access, supply, eligibility, partner capacity, data quality).
3. Adjust delivery: schedule, staffing, distribution point changes. Low regret, reversible.
4. Adjust design: targeting criteria, transfer value, component mix. Higher regret; require DG-01 grade evidence.
5. Escalate: donor or management decisions beyond the team's authority.

Defaults: verify data quality before convening any review; every corrective action gets an owner, a deadline and a verification method; the expected effect is written down so the next review can test whether it happened.

Escalate: an action without an owner is not an action; return it to the drafters.

Evidence to file: performance review report; action tracker entries.

## DG-10: Deciding what goes in the management report

Trigger: Day 13; every reporting cycle in a live response.

The one-page discipline: what we found (three bullets maximum), what it means (two bullets), what we will do (three actions with owners and dates), limitations (two bullets, honest ones).

| Situation | What to do with the number |
|---|---|
| Denominator under 30 cases | Label indicative; do not headline |
| Sub-group result contradicts the overall result | Report both; investigate before explaining it away |
| Data quality flag outstanding | Show the flag beside the affected number, not in an appendix |
| No trend data yet | Say so; a single round is a snapshot |

Default: the manager should be able to identify the action, the owner and the deadline from the dashboard alone in under two minutes.

Escalate: if a number would trigger a management decision and the data behind it fails DQA, hold the report until the DQA closes; a wrong number acted on is worse than a late number.

Evidence to file: dashboard; one-page management note; DQA status line.

Worked example: WE-04.

## Cross-guide dependencies

DG-02 feeds DG-04: a sample too small to disaggregate makes DQA findings on sub-groups meaningless.
DG-05 feeds DG-10: corrections approved under DG-05 are the only numbers DG-10 will headline.
DG-06 overrides everything: safeguarding referral stops any data workflow, including DG-09's response ladder.
DG-08 protects DG-07's clock: access failure moves the PDM schedule, it does not cancel accountability.

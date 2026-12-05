# Decision-first one-page notes: Humanitarian MEAL Boot Camp

**Scope:** Project TUMAINI's 20-day accelerated boot camp and the 24-chapter MEAL Mastery track. These notes are companion decision cards, not replacements for the complete daily breakdowns, worked examples, chapter notes, labs or assessments.

**Layout:** Each card opens with a real artefact from the repository, begins with the sentence "After this note, you can ...", explains the decision in plain language, names one frequent wrong intuition and gives an optional formalism lane.

**Evidence boundary:** Project TUMAINI and MMT data are synthetic training materials. Results are explicitly described as training examples, not evidence about real communities or programmes. Routine MEAL processes must not contain sensitive safeguarding disclosures.

## Track A: 24 MEAL Mastery chapters

## Chapter c01: What MEAL Is and Why It Exists

**After this note, you can explain which decision each MEAL function supports and draft a working MEAL charter.**

### Start with the artefact

Use the MMT scenario: three grants, 64 staff and teams across Nairobi, Marsabit and Lodwar. Compare a donor report, a routine monitoring table, a community feedback entry and a learning decision log. State who uses each one and what action follows.

### Main lane: plain language

MEAL connects evidence, accountability and decisions. A survey, dashboard or donor report is only a tool or output, not the whole function.

**Common wrong intuition:** Collecting more data is not the same as having a functioning MEAL system.

**Produce:** one-page charter, decision map and responsibility matrix.

<details>
<summary>Optional formalism lane</summary>

Define the system as a decision-and-accountability loop: question -> evidence -> interpretation -> decision -> answer-back -> learning. Assign decision rights and downward accountability.

</details>

---

## Chapter c02: Programme Cycle and Aid Ecosystem

**After this note, you can map the programme cycle and identify who is accountable at each transition.**

### Start with the artefact

Start with a donor agreement, partner workplan and field implementation schedule. Trace how an approved result becomes an activity, who funds it, who implements it, who receives the service and who verifies it.

### Main lane: plain language

A programme moves through design, approval, delivery, review and closure. Different organisations hold different responsibilities at each stage.

**Common wrong intuition:** A signed donor agreement does not replace accountability to the people affected by the programme.

**Produce:** programme-cycle map and actor responsibility table.

<details>
<summary>Optional formalism lane</summary>

Map actors as a governance network. Record authority, information rights, resources, dependencies and escalation at each programme-cycle stage.

</details>

---

## Chapter c03: Results Chains and Logframes

**After this note, you can turn an activity list into a coherent chain of outputs, outcomes and impact.**

### Start with the artefact

Start with the Programme A result statements in MMT: conservancies with approved and enforced grazing plans, scout certification, plot recovery and food-security outcomes. Classify each statement by result level and evidence source.

### Main lane: plain language

Activities are what the team does. Outputs are what it delivers. Outcomes are changes in behaviour or conditions. Impact is the longer-term change the programme contributes to.

**Common wrong intuition:** Training 120 people is an activity/output measure, not proof that a community outcome improved.

**Produce:** results chain, logframe and assumptions register.

<details>
<summary>Optional formalism lane</summary>

Represent the chain as inputs -> activities -> outputs -> outcomes -> impact, with assumptions and external factors at each link. A logframe is a structured summary, not proof of causality.

</details>

---

## Chapter c04: Theory of Change

**After this note, you can explain why a sequence of changes is expected and test its assumptions.**

### Start with the artefact

Start with MMT's proposed grazing and governance pathway. Show how trained scouts and enforceable grazing plans could change monitoring and resource use, then identify conditions that must hold for household outcomes to change.

### Main lane: plain language

A Theory of Change is an explanation of how change is expected to happen and what could interrupt it.

**Common wrong intuition:** Drawing arrows between boxes does not make an assumption true.

**Produce:** Theory of Change diagram and assumption test plan.

<details>
<summary>Optional formalism lane</summary>

State the mechanism, context, actors and assumptions for each causal link. Distinguish contribution logic from an identified causal effect.

</details>

---

## Chapter c05: Indicators

**After this note, you can register an indicator with a defined numerator, denominator, source and verification rule.**

### Start with the artefact

Start with the MMT scouts example: 47 of 120 trainees satisfy the certification rule, which is 39.2 percent. The training count, assessment count and certified count answer different questions. Use the scouts_assessments dataset and inspect the rule before using the percentage.

### Main lane: plain language

An indicator is a precise agreement about what is counted, how, from where, how often and by whom.

**Common wrong intuition:** The largest available number is not automatically the indicator that matches the logframe.

**Produce:** PIRS and indicator computation with denominator.

<details>
<summary>Optional formalism lane</summary>

For a proportion p_hat = numerator / denominator, define unit, eligibility rule, time period, baseline, target, source, frequency, owner and disaggregation before collection.

</details>

---

## Chapter c06: Designing the MEAL System

**After this note, you can design a feasible MEAL plan that links information needs to collection and use.**

### Start with the artefact

Start with an information-needs matrix for Programme A. For each management decision, specify the question, indicator, source, frequency, owner, cost and action if the result is off track.

### Main lane: plain language

A MEAL system should collect information that someone will use, at a frequency the programme can afford.

**Common wrong intuition:** A collection calendar is not a MEAL system if it has no owner or decision linked to the data.

**Produce:** MEAL plan, calendar, responsibility matrix and budget assumptions.

<details>
<summary>Optional formalism lane</summary>

Optimise the information system under constraints: decision value, collection burden, data quality, privacy risk, budget and staff capacity.

</details>

---

## Chapter c07: Quantitative Methods and Sampling

**After this note, you can choose a sampling design and state the population the result can represent.**

### Start with the artefact

Start with the MMT household panel and the sampling frame. Identify the population, strata, sampling unit, nonresponse risk and whether the question needs a census, probability sample or rapid directional evidence.

### Main lane: plain language

A sample can only represent the population and process from which it was selected.

**Common wrong intuition:** A large sample cannot repair a frame that excludes the households you need to understand.

**Produce:** sampling protocol, sample allocation and representativeness limits.

<details>
<summary>Optional formalism lane</summary>

For a simple proportion, SE(p_hat) is approximately sqrt(p_hat(1-p_hat)/n); adjust for design effect, finite population and nonresponse where appropriate.

</details>

---

## Chapter c08: Qualitative and Participatory Methods

**After this note, you can turn interview and focus-group material into a traceable theme and decision.**

### Start with the artefact

Start with the six synthetic focus group transcripts in MMT. Choose a coding frame, identify a short excerpt, assign a code and show how the theme links to a decision. Record whose perspective is absent.

### Main lane: plain language

Qualitative evidence explains meaning, experience and mechanisms. It should retain context and difference, not just count repeated words.

**Common wrong intuition:** One memorable quotation is not evidence that everyone shares the same experience.

**Produce:** codebook, coded excerpt matrix and theme-to-decision table.

<details>
<summary>Optional formalism lane</summary>

Use a transparent coding framework, maintain an audit trail from excerpt to code to theme, and document reflexivity, saturation logic and divergent cases.

</details>

---

## Chapter c09: Digital Data Collection

**After this note, you can design a Kobo/XLSForm field that validates data without forcing an unsafe answer.**

### Start with the artefact

Start with the repository's XLSForm survey and choices sheets. Inspect required fields, relevance conditions, constraints and labels. Test a valid response, an out-of-range value, a skipped question and an offline submission.

### Main lane: plain language

A digital form can prevent some mistakes, but validation must reflect how people answer in real conditions.

**Common wrong intuition:** Making every field required can create fabricated answers or unsafe disclosures.

**Produce:** XLSForm, test cases and enumerator guidance.

<details>
<summary>Optional formalism lane</summary>

Define each field's type, constraint, relevance, requiredness, label language and validation message. Test form logic, versioning, offline sync and metadata handling.

</details>

---

## Chapter c10: Data Management, Ethics and Protection

**After this note, you can set access, retention and referral boundaries for sensitive programme data.**

### Start with the artefact

Start with a data-flow diagram showing collection, transfer, storage, analysis, sharing and deletion. Mark personal identifiers, sensitive disclosures, access roles and the approved referral route.

### Main lane: plain language

Data protection is part of programme quality. Collect only what is needed and do not place safeguarding details in routine MEAL files.

**Common wrong intuition:** A password-protected spreadsheet is not a complete data-protection plan.

**Produce:** data-flow map, access matrix, retention schedule and referral protocol.

<details>
<summary>Optional formalism lane</summary>

Apply purpose limitation, minimisation, access control, retention limits, encryption and controlled disclosure. Separate routine complaints from sensitive protection cases and document the referral boundary.

</details>

---

## Chapter c11: Quantitative Analysis

**After this note, you can reproduce a reported statistic from its source rows and explain its denominator.**

### Start with the artefact

Start with the PDM worked example: 123 raw submissions contain 120 unique submission IDs; three rows are exact duplicates. Work from the raw file in a separate analysis copy, reconcile unmatched IDs and calculate each reported measure.

### Main lane: plain language

A statistic is trustworthy when another analyst can trace it to records and rules.

**Common wrong intuition:** A row count is not automatically a count of unique households or people.

**Produce:** reproducible script, DQA table and interpretation note.

<details>
<summary>Optional formalism lane</summary>

State the unit of analysis, deduplication rule, inclusion criteria and aggregation. Keep raw source unchanged and preserve a DQA log for every transformation.

</details>

---

## Chapter c12: Qualitative Analysis

**After this note, you can show how a theme is supported by evidence and where it does not apply.**

### Start with the artefact

Start with an MMT focus-group excerpt and the coding matrix. Trace a conclusion back to multiple source segments and include at least one divergent or negative case.

### Main lane: plain language

A theme is an evidence-backed pattern, not a sentence written by the analyst.

**Common wrong intuition:** A theme appearing often in one transcript is not automatically widespread across the population.

**Produce:** coded evidence matrix and bounded thematic narrative.

<details>
<summary>Optional formalism lane</summary>

Use a documented codebook, coder memo, source references and negative-case analysis; distinguish descriptive theme frequency from population prevalence.

</details>

---

## Chapter c13: Monitoring Operations

**After this note, you can turn routine monitoring data into an action with an owner and deadline.**

### Start with the artefact

Start with the monitoring dashboard and variance report. Identify a missed target, inspect its source data and record the management action, owner, due date and follow-up measure.

### Main lane: plain language

Monitoring only helps when a team uses it to adjust implementation.

**Common wrong intuition:** A red dashboard tile is not an action plan.

**Produce:** monitoring report and tracked action log.

<details>
<summary>Optional formalism lane</summary>

Set thresholds, escalation rules, review cadence and an action register. Monitor both indicator change and the quality/coverage of the monitoring process.

</details>

---

## Chapter c14: Visualisation, Reporting and Use

**After this note, you can build a chart that states the finding without hiding the denominator or uncertainty.**

### Start with the artefact

Start with an MMT trend chart and its underlying numerator/denominator table. Check the period, missing observations, sample size and whether a group is comparable before writing the headline.

### Main lane: plain language

A good report lets a decision-maker see what happened, how certain it is and what should happen next.

**Common wrong intuition:** A polished chart can still mislead if the axis, denominator or comparison group is hidden.

**Produce:** decision-ready chart, narrative and recommendation register.

<details>
<summary>Optional formalism lane</summary>

Choose visual encodings according to measurement level and comparison. Annotate denominator, period, source and uncertainty; distinguish trend, target and causal evidence.

</details>

---

## Chapter c15: Evaluation Fundamentals and Management

**After this note, you can turn an evaluation purpose into answerable questions and an evaluation matrix.**

### Start with the artefact

Start with an evaluation ToR and the programme's intended users. Match each evaluation question to a criterion, judgement standard, evidence source, method and responsibility.

### Main lane: plain language

Evaluation makes a systematic judgement about merit, value or significance. The questions determine which evidence is needed.

**Common wrong intuition:** A long list of evaluation questions does not guarantee an evaluable design.

**Produce:** evaluation ToR, matrix and use plan.

<details>
<summary>Optional formalism lane</summary>

Build an evaluation matrix linking question, criterion, indicator/judgement standard, source, method, analysis and limitation. Separate use, independence and governance roles.

</details>

---

## Chapter c16: Impact Evaluation and Causal Inference

**After this note, you can interpret a difference-in-differences estimate and state the assumption behind the claim.**

### Start with the artefact

Start with the synthetic MMT household panel: treatment income rose KES 1,821.19 and comparison income KES 310.50. Their difference in changes is KES 1,510.69; the reported HC1 standard error is KES 233.02 and the 95% interval is KES 1,053.97 to KES 1,967.41. This is a training result, not evidence about real households.

### Main lane: plain language

The comparison group helps account for background change, but the design depends on the groups having followed parallel trends without treatment.

**Common wrong intuition:** The treated group's before-after increase is not the programme effect by itself.

**Produce:** recomputed DiD table, assumption checks and bounded causal memo.

<details>
<summary>Optional formalism lane</summary>

The DiD estimand is (Y_T,post-Y_T,pre) - (Y_C,post-Y_C,pre). State parallel trends, no differential composition change, no spillovers and the inference level.

</details>

---

## Chapter c17: Theory-Based and Participatory Evaluation

**After this note, you can test a programme mechanism using evidence from different stakeholders.**

### Start with the artefact

Start with the ToC assumptions and a matrix matching each causal link to quantitative indicators and participant perspectives. Identify where evidence agrees and where it conflicts.

### Main lane: plain language

Theory-based evaluation checks whether the expected pathway happened and why. Participatory evaluation asks whose interpretation shapes the judgement.

**Common wrong intuition:** A plausible story is not proof that the mechanism operated.

**Produce:** mechanism evidence matrix and rival-explanation note.

<details>
<summary>Optional formalism lane</summary>

Use contribution analysis or realist reasoning to test rival explanations, context-mechanism-outcome patterns and stakeholder interpretation.

</details>

---

## Chapter c18: Economic Evaluation and Value for Money

**After this note, you can compare costs with outputs and outcomes without hiding the basis of comparison.**

### Start with the artefact

Start with a cost ledger, output table and outcome measure. State whose costs are included, the period, currency, unit and quality assumptions before calculating unit cost or value-for-money judgements.

### Main lane: plain language

Cost-efficiency is not the same as effectiveness, and a low unit cost can reflect lower quality or exclusion.

**Common wrong intuition:** A lower cost per participant is not better value if the intended result was not achieved.

**Produce:** cost workbook, unit-cost calculation and VfM narrative.

<details>
<summary>Optional formalism lane</summary>

For unit cost, define C_total / Q_valid, with explicit cost boundary, price year and output quality. Discount future costs/benefits only under stated assumptions.

</details>

---

## Chapter c19: Accountability to Affected Populations

**After this note, you can distinguish routine feedback, referral and closure in the complaints mechanism.**

### Start with the artefact

Start with the synthetic community feedback log. A case marked Referred through approved pathway is not the same as Closed. Track the response obligation without moving sensitive details into routine reporting.

### Main lane: plain language

Accountability requires safe channels, timely response and answer-back to communities.

**Common wrong intuition:** Referral is not resolution, and a closed ticket does not prove that the person received an answer.

**Produce:** CFM workflow, status audit and community answer-back evidence.

<details>
<summary>Optional formalism lane</summary>

Track receipt, triage, referral, action, response and closure as distinct states. Report safe aggregate categories and suppress small cells where disclosure is possible.

</details>

---

## Chapter c20: Learning and Adaptive Management

**After this note, you can turn an evidence review into a documented change in programme practice.**

### Start with the artefact

Start with a decision log showing evidence reviewed, interpretation, alternative options, decision owner, action and date. Trace the next monitoring cycle to see whether the change was implemented.

### Main lane: plain language

Learning means changing an assumption, practice or decision because evidence or experience warrants it.

**Common wrong intuition:** A workshop is not learning unless it changes or confirms an action with a reason.

**Produce:** learning brief, decision log and follow-up evidence.

<details>
<summary>Optional formalism lane</summary>

Use an adaptive cycle: observe -> interpret -> decide -> act -> review. Record the hypothesis being tested and the observation that would trigger another change.

</details>

---

## Chapter c21: Sector Playbooks and Biodiversity MRV

**After this note, you can choose a sector measure and verification method that matches the ecological or service question.**

### Start with the artefact

Start with the MMT transect plot records and scout assessments. Inspect the plot grain, season and ecological thresholds; verify a scout measure against the agreed certification rule. The thresholds are programme conventions for the simulation.

### Main lane: plain language

A sector playbook adapts MEAL methods to a specific technical question; it does not remove the need to verify context and measurement quality.

**Common wrong intuition:** A species count, service output or remote-sensing pixel is not automatically an outcome indicator.

**Produce:** sector indicator specification and verification protocol.

<details>
<summary>Optional formalism lane</summary>

Define measurement unit, sampling frame, protocol, detection limitations and validation method. For MRV, distinguish activity data, emission/removal factors and uncertainty.

</details>

---

## Chapter c22: Digital and Advanced MEAL

**After this note, you can design a traceable data pipeline from field capture to decision dashboard.**

### Start with the artefact

Start with the MMT pipeline: Kobo capture, validation, controlled storage, analysis, dashboard and decision record. Identify where data version, quality flag and owner are recorded.

### Main lane: plain language

Digital tools should strengthen the evidence chain, not hide it.

**Common wrong intuition:** A real-time dashboard is not automatically accurate or decision-ready.

**Produce:** pipeline diagram, data dictionary and quality-flag log.

<details>
<summary>Optional formalism lane</summary>

Model the data pipeline as versioned stages with schema checks, quality flags, access controls and lineage. Test missing, duplicate, delayed and invalid records.

</details>

---

## Chapter c23: MEAL Leadership and the Profession

**After this note, you can defend evidence integrity when organisational pressure conflicts with technical judgement.**

### Start with the artefact

Start with a draft management report whose headline overstates what the data show. Write the correction, explain it to the programme manager and record who approves the final wording.

### Main lane: plain language

MEAL leadership protects the credibility and usefulness of evidence, including when a finding is uncomfortable.

**Common wrong intuition:** The most senior person in the room does not get to change a denominator or causal conclusion without documentation.

**Produce:** leadership decision memo and evidence-integrity protocol.

<details>
<summary>Optional formalism lane</summary>

Use decision rights, escalation and independence safeguards. Maintain version control for indicators, methods and conclusions; record dissent and resolution.

</details>

---

## Chapter c24: Capstone: Full MEAL System Defence

**After this note, you can assemble and defend a coherent MEAL system using traceable evidence.**

### Start with the artefact

Start with the MMT capstone dossier: charter, logframe, Theory of Change, PIRS, methods, data management, analysis pack, AAP loop, learning products and six synthetic datasets. Trace one headline claim from report to code to source row.

### Main lane: plain language

The capstone is a connected system defence, not a memory test about 24 chapters.

**Common wrong intuition:** A polished dashboard cannot compensate for an untraceable result or an unsafe referral process.

**Produce:** integrated dossier, evidence crosswalk and panel defence.

<details>
<summary>Optional formalism lane</summary>

Traceability links purpose, design, source, method, estimate, limitation, decision and answer-back. A defence must state what is known, assumed, unverified and outside scope.

</details>

---

## Track B: 20-day Project TUMAINI boot camp

## Day 01: Project induction and MEAL roles

**After this note, you can map ten near-term decisions to the evidence and role that each requires.**

### Start with the artefact

Start with the Project TUMAINI case brief: 12-week flood response, planned 600 households, three fictional communities and 12 enumerators. Build the decision-needs matrix for eligibility, transfer value, distribution schedule and feedback routes.

### Main lane: plain language

The first task is to identify which decisions the response must make and who owns them.

**Common wrong intuition:** MEAL is not the person who collects every form; it is a system of shared decision responsibility.

**Produce:** decision-needs matrix and responsibility map.

<details>
<summary>Optional formalism lane</summary>

Model a RACI-style responsibility matrix and tie each decision to the minimum evidence required.

</details>

---

## Day 02: Humanitarian standards and accountability

**After this note, you can turn a standard commitment into an observable field practice.**

### Start with the artefact

Start with a CHS commitment and the TUMAINI field procedure that should demonstrate it. Record the practice, who experiences it, evidence source and owner. Separate routine complaints from sensitive disclosures.

### Main lane: plain language

A standard matters when people can observe whether the organisation is doing what it promised.

**Common wrong intuition:** Quoting a standard in a report does not prove that the commitment was delivered.

**Produce:** standards application table and accountability risk checklist.

<details>
<summary>Optional formalism lane</summary>

Create a standards-to-practice matrix with indicator, verification source, responsible role and escalation path.

</details>

---

## Day 03: Needs assessment

**After this note, you can select a rapid assessment method that fits the decision and time available.**

### Start with the artefact

Start with the assessment decision matrix: eligibility, market conditions, service gaps or programme design. Use a rapid assessment only for the immediate decision, and record what the full assessment must still answer.

### Main lane: plain language

The method depends on the question and the urgency. Rapid evidence is useful for direction, not necessarily for population estimates.

**Common wrong intuition:** A few convenient interviews cannot establish prevalence across all households.

**Produce:** needs assessment plan and limitations note.

<details>
<summary>Optional formalism lane</summary>

Define population, unit, sampling approach, decision deadline and the limit of inference for each assessment question.

</details>

---

## Day 04: Stakeholder analysis and participation

**After this note, you can identify whose voice is missing from the planned consultation.**

### Start with the artefact

Start with a stakeholder map that lists affected groups, local structures, partners and duty bearers. Mark who has influence, who bears risk and who is absent from the proposed consultation.

### Main lane: plain language

Participation is not just inviting the most visible representatives. Check which groups may be excluded or face barriers to speaking safely.

**Common wrong intuition:** A stakeholder list is not a participation plan.

**Produce:** stakeholder map and participation plan.

<details>
<summary>Optional formalism lane</summary>

Map influence, interest, exposure and access; specify safe channels, representation and feedback-back mechanisms for each group.

</details>

---

## Day 05: Theory of Change and logframe

**After this note, you can connect an output to an outcome through explicit assumptions.**

### Start with the artefact

Start with the TUMAINI flood response output and intended household outcome. Draw the chain, add external conditions and write what evidence would show that each link is working.

### Main lane: plain language

A logframe summarises expected results. A Theory of Change explains the pathway and assumptions.

**Common wrong intuition:** Activities completed do not prove outcomes achieved.

**Produce:** ToC diagram, logframe and assumptions register.

<details>
<summary>Optional formalism lane</summary>

Specify a directed causal chain with assumptions and contextual conditions; select indicators at each result level.

</details>

---

## Day 06: Indicators

**After this note, you can write one computable indicator and show its numerator and denominator.**

### Start with the artefact

Start with a PDM or service-delivery record. Decide whether the unit is submission, household or person; then state the qualifying numerator and eligible denominator. Never use the full caseload if the data are only a sample.

### Main lane: plain language

A percentage is meaningful only when the numerator and denominator refer to the right unit and population.

**Common wrong intuition:** Counting survey submissions as unique households can inflate reach.

**Produce:** PIRS entry and indicator computation.

<details>
<summary>Optional formalism lane</summary>

Define an indicator as a function of eligible records after deduplication, with exact inclusion criteria and period.

</details>

---

## Day 07: MEAL plan

**After this note, you can link each information product to a named decision, owner and schedule.**

### Start with the artefact

Start with the decision-needs matrix from Day 01. For each decision, write the data source, frequency, responsible team, review forum and action if an indicator misses its threshold.

### Main lane: plain language

A MEAL plan is an operating schedule for useful evidence, not just a list of surveys.

**Common wrong intuition:** Collecting an indicator every week is wasteful if no one reviews it or acts on it.

**Produce:** MEAL plan, calendar and responsibility assignment.

<details>
<summary>Optional formalism lane</summary>

Optimise a monitoring plan across decision value, cost, data quality and operational capacity.

</details>

---

## Day 08: Questionnaire and qualitative tools

**After this note, you can write questions that produce usable evidence without pressuring respondents.**

### Start with the artefact

Start with one question from the TUMAINI questionnaire and its response options. Check whether the wording is neutral, answerable, relevant and safe; pair it with a focus-group prompt where explanation is needed.

### Main lane: plain language

A question should collect information the programme needs and the respondent can safely provide.

**Common wrong intuition:** Leading questions and forced responses can manufacture the evidence they appear to measure.

**Produce:** questionnaire review matrix and qualitative guide.

<details>
<summary>Optional formalism lane</summary>

Map each question to a construct, response scale, skip condition, source and analysis plan. Pilot for comprehension and burden.

</details>

---

## Day 09: KoboToolbox and XLSForm

**After this note, you can test the form's relevance, requiredness and constraint rules before field deployment.**

### Start with the artefact

Start with the repository's XLSForm `survey.csv`, `choices.csv` and `settings.csv`. Test a valid response, a skipped field, an out-of-range response and an invalid choice. Inspect the exact constraint and relevance rules.

### Main lane: plain language

A digital form should guide correct entry without forcing a respondent to invent an answer.

**Common wrong intuition:** A required field is not always a good data-quality control; it can create false values.

**Produce:** tested XLSForm, version note and test results.

<details>
<summary>Optional formalism lane</summary>

Review XLSForm type, name, label, required, relevant and constraint expressions. Version and test the instrument before release.

</details>

---

## Day 10: Field deployment

**After this note, you can confirm people, devices, permissions and safe procedures before collection starts.**

### Start with the artefact

Start with the enumerator training and deployment checklist. Verify device setup, offline process, form version, consent script, supervisor contact, referral route and upload plan.

### Main lane: plain language

Deployment readiness includes people and protection, not only a working form.

**Common wrong intuition:** A form that opens on one device is not proof that the field team is ready.

**Produce:** deployment checklist and enumerator readiness record.

<details>
<summary>Optional formalism lane</summary>

Use a deployment gate with explicit prerequisites, owners, verification evidence and stop conditions.

</details>

---

## Day 11: Data management and DQA

**After this note, you can preserve the raw export and report every cleaning rule.**

### Start with the artefact

Start with the synthetic PDM export: 123 rows, 120 unique submission IDs and three exact duplicate rows. Create a separate analysis copy, inspect the repeated IDs and keep a DQA log.

### Main lane: plain language

Do not overwrite raw data. Make each correction visible and reproducible.

**Common wrong intuition:** Deleting duplicate rows without checking whether the repeated records are identical can remove valid submissions.

**Produce:** DQA log, clean analysis copy and reconciliation table.

<details>
<summary>Optional formalism lane</summary>

Use immutable raw data, unique-key checks, parse validation and logged transformations. Reconcile row counts before and after each rule.

</details>

---

## Day 12: Data analysis

**After this note, you can report a sample statistic without claiming it represents the entire caseload.**

### Start with the artefact

Start with WE-01: 43 of 81 unique PDM-sampled assisted households were recorded as displaced at baseline, or 53.1 percent. The worked example explicitly says this is a sample profile, not coverage of all 600 target households.

### Main lane: plain language

The denominator controls the meaning of the result. State exactly who is included.

**Common wrong intuition:** A sample's percentage is not automatically the project's coverage rate.

**Produce:** analysis table and bounded interpretation.

<details>
<summary>Optional formalism lane</summary>

Report numerator, denominator, unit, sampling frame, missingness and uncertainty. Restrict inference to the population supported by the design.

</details>

---

## Day 13: Dashboard and reporting

**After this note, you can design a dashboard tile that includes a meaningful denominator and a clear action.**

### Start with the artefact

Start with one TUMAINI indicator and its source table. Show the time period, numerator/denominator, target, missingness and the manager who should act when the result is off track.

### Main lane: plain language

A dashboard should help a manager make a decision quickly, while preserving enough context to avoid misreading the number.

**Common wrong intuition:** A colour-coded status without a definition or action owner is decoration.

**Produce:** dashboard mock-up and one-page decision brief.

<details>
<summary>Optional formalism lane</summary>

Define metric metadata, aggregation rule, refresh date and alert condition. Show limitations and avoid unsupported causal language.

</details>

---

## Day 14: Community feedback and complaints

**After this note, you can separate cases that are closed from those referred through a specialist pathway.**

### Start with the artefact

Start with the synthetic community feedback log. Identify statuses such as Closed, In progress, Pending response and Referred through approved pathway. Decide what aggregate information can be reported safely.

### Main lane: plain language

A referral is not the same as resolving a complaint. The organisation must still manage the response obligation safely.

**Common wrong intuition:** Do not mark a case closed merely because it was referred, and do not put sensitive disclosure details in routine MEAL logs.

**Produce:** CFM status audit and safe reporting rule.

<details>
<summary>Optional formalism lane</summary>

Model feedback as a controlled state machine with restricted pathways for sensitive cases and separate indicators for referral, action and answer-back.

</details>

---

## Day 15: Adaptive management review

**After this note, you can turn a variance into a decision, named owner and follow-up date.**

### Start with the artefact

Start with the Day 13 dashboard and the action tracker. Choose one underperforming indicator, examine data quality and context, then record whether the response is adapt, continue, investigate or escalate.

### Main lane: plain language

A review meeting should end with a decision and a check on whether it worked.

**Common wrong intuition:** Changing the activity without recording why makes later evaluation harder.

**Produce:** decision log and revised workplan.

<details>
<summary>Optional formalism lane</summary>

Use an adaptive decision log: evidence, interpretation, options, decision owner, expected mechanism, deadline and follow-up measure.

</details>

---

## Day 16: Evaluation design

**After this note, you can write evaluation questions that match the intervention and intended use.**

### Start with the artefact

Start with the evaluation ToR and programme logic. Match each question to criteria, intended users, judgement standard, source and method. Identify questions the available data cannot answer.

### Main lane: plain language

An evaluation begins with the judgement and use, not the tool or sample formula.

**Common wrong intuition:** A survey cannot answer every evaluation question.

**Produce:** evaluation ToR and evaluation matrix.

<details>
<summary>Optional formalism lane</summary>

Build an evaluation matrix and define design validity, ethical safeguards, scope and use before selecting collection instruments.

</details>

---

## Day 17: Evaluation methods and sampling

**After this note, you can select a method and sample that support the evaluation question.**

### Start with the artefact

Start with the sampling worksheet for the 600-household caseload. For quantitative work, state confidence, margin of error, expected proportion and design effect. For qualitative work, state whose perspectives must be represented and how saturation will be assessed.

### Main lane: plain language

Sampling is a design decision, not a fixed number copied from a previous project.

**Common wrong intuition:** A sample-size formula does not correct a biased sampling frame or nonresponse.

**Produce:** sampling plan, allocation table and field approach.

<details>
<summary>Optional formalism lane</summary>

Show the sample calculation inputs and assumptions. For qualitative work, justify purposive selection, diversity and stopping logic.

</details>

---

## Day 18: Evaluation evidence synthesis

**After this note, you can compare evidence sources and state where they agree, differ or remain uncertain.**

### Start with the artefact

Start with an evidence matrix linking findings from survey data, monitoring records, interviews and observation to one evaluation question. Keep contradictory findings visible rather than averaging them away.

### Main lane: plain language

Synthesis is the process of weighing multiple sources against a question and explaining what each can support.

**Common wrong intuition:** Three sources repeating the same unverified claim are not necessarily triangulation.

**Produce:** evidence matrix and synthesis narrative.

<details>
<summary>Optional formalism lane</summary>

Assess source quality, independence, relevance and convergence. Record contradictions, missing evidence and confidence in each judgement.

</details>

---

## Day 19: Learning and management response

**After this note, you can convert an evaluation recommendation into an owner, action and review date.**

### Start with the artefact

Start with a management response table containing recommendation, agreed/disagreed decision, reason, owner, due date and verification measure.

### Main lane: plain language

A recommendation matters when an accountable person accepts or explains why it is not being adopted.

**Common wrong intuition:** A report recommendation is not implemented simply because management has received the report.

**Produce:** management response and follow-up tracker.

<details>
<summary>Optional formalism lane</summary>

Track recommendations as actions with status, responsibility, milestones and evidence of completion or reasoned non-acceptance.

</details>

---

## Day 20: Capstone

**After this note, you can defend an integrated MEAL system and trace one result from source to decision.**

### Start with the artefact

Start with the team's final dossier: assessment, stakeholder map, ToC, logframe, PIRS, Kobo form, DQA log, analysis, dashboard, feedback mechanism, evaluation matrix and management response. Trace one headline statistic to raw records and a management action.

### Main lane: plain language

A capstone proves that the parts of a MEAL system work together and that the learner can explain its limits.

**Common wrong intuition:** A polished presentation cannot hide an untraceable result, unsafe referral or missing denominator.

**Produce:** capstone dossier, traceability matrix and individual defence.

<details>
<summary>Optional formalism lane</summary>

Use a traceability matrix from programme decision to source, method, result, limitation, response and learning action.

</details>

---

## Cohort feedback and revision loop

No learner-question register was found in the repository reviewed. The community feedback log is an operational MEAL dataset, not a learner Q&A record. This release therefore does not claim that any question has been asked twice.

After each learner cohort, facilitators record de-identified questions by track, chapter/day, learner level and cohort. Count distinct learners raising an equivalent conceptual question. When at least two learners in the same cohort ask the same conceptual question, add a short FAQ, misconception check or worked example to the next version of the relevant note. Record the edit date, reason and changed section. Do not store learner names, contact details, safeguarding information or identifiable assignments in the public repository.


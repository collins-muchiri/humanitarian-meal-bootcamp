# Lab C22: Digital and Advanced MEAL

## Purpose

Design and document an end-to-end digital MEAL pipeline for the wash_sensors feed. Deliver a pipeline map from sensor record to decision; validation rules and a review workflow for pass, review and fail quality flags; a dashboard sketch with named decision owners and cadence; an interoperability note with version-sensitive claims marked UNVERIFIED, including IATI; a responsible automation guardrail register separating automated detection from human judgement; and a remote monitoring equity plan for the 40 percent low-connectivity context.

## Materials

- wash_sensors.csv with its data dictionary and DQA note in tools/data/mmt/.
- Chapter notes for c09, c13, c14 and c22.
- Spreadsheet, diagramming or text editor.
- No real beneficiary data.

## Steps

1. Audit the raw feed: confirm 1,260 rows at a grain of 14 boreholes x 90 days from 1 July 2026 (simulation assumption), unique borehole-date pairs, downtime between 0 and 24 hours, non-negative yield, and missing days kept distinct from zero-downtime days.
2. Define validation rules and the review workflow for pass, review and fail flags, including who disposes of each flagged case and by when.
3. Design the dashboard sketch: widgets, cadence, named decision owners, and the decision each widget supports.
4. Draft the interoperability note: mark IATI and any legal claim UNVERIFIED and state "verify current standard version at use time" beside each.
5. Write the automation guardrail register: what is automated, what stays human, logging, escalation, reversibility, and the category 5 safeguarding referral boundary.
6. Produce the equity plan for low-connectivity sites with coverage denominators, run a peer reproduction check, and save a dated version with a change log.

## Acceptance criteria

- Every widget and alert maps to a decision, owner and cadence.
- Validation rules cover row count, key uniqueness, value ranges and missingness handling.
- The review workflow distinguishes sensor-process flags from verified safety results.
- All version-sensitive claims are marked UNVERIFIED with a scheduled verification action.
- The automation register states logging, escalation, reversibility and the safeguarding boundary.
- The equity plan reports coverage denominators for connected and unconnected sites.

## Reset steps

1. Archive the previous attempt and restart from the raw feed only.
2. Re-run the audit checks from scratch.
3. Rebuild the components in order: validation, workflow, dashboard, interoperability, guardrails, equity.
4. Compare the rebuilt pack with the acceptance criteria.

## Submission

Submit the pipeline pack, a 150-250 word rationale explaining your design choices, and a short list of unresolved questions.

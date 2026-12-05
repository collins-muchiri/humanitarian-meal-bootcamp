# Lab C13: Monitoring Operations

## Purpose

Build a monitoring operations pack for MMT. Include a monthly routine calendar with owners and dates for the plots and wash_sensors streams; a validation rule set applied at submission; a spot-check and back-check protocol with sampling approach and documentation; an exception log covering the wash_sensors review and fail rows and plots completeness, with owners, resolutions and annotations; and a tracker summary that reports timeliness, completeness and quality flags with denominators, including the 1,260-row sensor window from 1 July 2026 (simulation assumption) and the 96-plot, two-season workflow.

## Materials

- The plots_transects and wash_sensors data dictionaries and the c13 chapter notes.
- Spreadsheet or text editor for the calendar, rules, exception log and tracker summary.
- The c06 MEAL plan and reporting calendar for Programme A and B obligations.
- No real beneficiary data.

## Steps

1. Draft the monthly routine calendar: each data event, its date, its owner and its quality step, for both streams.
2. Write the validation rule set applied at submission: permitted ranges, mandatory fields, allowed categories and expected record counts.
3. Design the spot-check and back-check protocol: what is sampled, how often, by whom, and how results are documented.
4. Build the exception log: every wash_sensors row flagged review or fail and any plots gap, each with a named owner, due date, and resolution or annotation.
5. Produce the tracker summary: timeliness, completeness and flag shares with denominators, including the 1,260-row window and the 96-plot, two-season workflow.
6. Mark any invented scheduling detail as a PROVISIONAL simulation assumption and check every figure against the scenario.
7. Have a colleague trace one record from capture to tracker using only your pack, and fix anything they cannot follow.

## Acceptance criteria

- Every routine event has an owner, a date and a quality step.
- Validation rules are concrete enough to apply at submission without interpretation.
- Every flagged or missing record has an exception entry with an owner and an outcome.
- The tracker summary reports flags and completeness with denominators and hides nothing.
- Season comparability rules are stated for the plots stream.
- No sensitive-complaint or safeguarding pathway is mixed into the monitoring workflow.

## Reset steps

1. Start from the scenario facts and the two data dictionaries; discard previous drafts.
2. Keep only the stream definitions and expected record counts.
3. Rebuild the calendar, rules, log and tracker through the documented steps, not by editing the previous pack.
4. Compare your new version with the acceptance criteria.

## Submission

Submit the operations pack, a 150-250 word rationale explaining your QA sampling choices and exception resolutions, and a short list of unresolved questions.

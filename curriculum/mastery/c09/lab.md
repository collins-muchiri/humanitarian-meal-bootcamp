# Lab C09: Digital Data Collection

## Purpose

Produce a digital data collection design pack for Programme B borehole monitoring. Include a form specification with identifiers, controlled vocabularies, skip logic and constraints aligned to the wash_sensors fields; a low-connectivity protocol covering offline capture, sync routines and paper fallback; a quality flag review workflow with named roles and resolution records; a pilot and training outline; and a data flow map from device to secure storage. Mark the 15-day dashboard deadline and any invented schedule as a PROVISIONAL simulation assumption.

## Materials

- wash_sensors.csv and its data dictionary in tools/data/mmt/.
- The chapter notes, the c06 notes and the MMT simulation profile.
- Text editor or spreadsheet; no software installation is required.
- No real beneficiary data.

## Steps

1. Write the form specification: borehole_id from the controlled list of 14, functionality question, downtime_hours constrained to 0 to 24, yield_litres constrained to 0 or more, and one GPS point per borehole.
2. Draft the low-connectivity protocol: offline capture, visible sync queue, end-of-day sync routine, paper fallback with transcription and reconciliation steps.
3. Design the quality flag review workflow: who inspects review and fail rows, within what interval, and what a resolution record contains.
4. Outline the pilot: sites, testers, what to observe, how fixes increment the form version.
5. Draft the training outline covering operation, consent for media and location, and device security.
6. Draw the data flow map from device to secure storage with an owner and a check at every hop, and mark the 15-day dashboard deadline as PROVISIONAL.
7. Check every field against the wash_sensors data dictionary and mark anything invented as a simulation assumption.

## Acceptance criteria

- Every form rule traces to a data dictionary field or a stated protection requirement.
- Skip logic and constraints demonstrably prevent out-of-range or irrelevant entries.
- The low-connectivity protocol keeps records safe without connectivity and reconciles paper fallback.
- The flag review workflow names roles, intervals and resolution records for review and fail rows.
- The data flow map has an owner and a check at every hop, ending in secure storage.
- Invented dates and schedules are labelled PROVISIONAL simulation assumptions.

## Reset steps

1. Duplicate a blank template or rebuild the pack headings from the chapter sections.
2. Remove previous answers and retain only the scenario facts and data dictionary fields.
3. Rebuild from the information need, not by editing the final answer.
4. Compare the new version with the acceptance criteria.

## Submission

Submit the design pack, a 150-250 word rationale explaining your form rules, connectivity plan and flag workflow, and a short list of unresolved questions.

---
id: c09
title: "Digital Data Collection"
level: "L1"
hours: 12
prerequisites:
  - c06
outcomes:
  - "Specify a digital data collection design for an MMT information need, including identifiers, skip logic and constraints."
  - "Plan a low-connectivity collection workflow with offline capture, store and forward sync and a paper fallback route."
  - "Operate a quality flag review workflow for sensor data and state what a flag does and does not prove."
  - "Map the data flow from device capture to secure storage with owners, checks and version control."
  - "Prepare a pilot and training plan before any digital rollout."
verified_on: "2026-12-05"
sources:
  - "https://handbook.corehumanitarianstandard.org/en/chs/2024"
  - "https://spherestandards.org/handbook/"
  - "https://www.wfp.org/publications/consolidated-approach-reporting-indicators-food-security-cari"
  - "https://www.odpc.go.ke/"
  - "https://www.oecd.org/en/publications/development-co-operation-tips-tools-insights-practices_be69e0cf-en/managing-for-sustainable-development-results_8e326a5d-en.html"
datasets_used:
  - wash_sensors
gate: null
---

# C09: Digital Data Collection

## 1. Why this matters (MMT scenario)

MMT’s Programme B must deliver a quarterly WASH dashboard within 15 calendar days of quarter-end, a date treated in this simulation as a PROVISIONAL assumption, for a set of monitored boreholes. Programme A meanwhile reports that 40 percent of its target areas have unreliable connectivity, so a digital form that assumes constant internet will silently lose records in exactly the places where evidence matters most. The synthetic dataset wash_sensors.csv shows the second face of digital collection: automated telemetry. It holds 1,260 rows covering 14 boreholes over 90 days from 1 July 2026 to 28 September 2026, with daily yield_litres, downtime_hours and a quality_flag of pass, review or fail. In this quarter, 1,148 rows pass, 83 are flagged for review and 29 fail. A dashboard built on unreviewed flags is a dashboard built on unverified claims. This chapter teaches the digital collection lifecycle from information needs to secure storage: choosing tools, designing forms with skip logic and constraints, collecting offline, reviewing sensor flags, and testing and training before rollout.

## 2. Definitions

- **Digital data collection:** Capturing programme data through electronic forms, devices or automated sensors rather than manual paper aggregation.
- **Offline-first design:** A form and platform built to capture, save and queue records without connectivity, syncing when a connection is available.
- **Store and forward:** The pattern in which completed records are held safely on the device and forwarded to a server later, without losing order or duplicates.
- **Skip logic:** Form rules that show later questions only when earlier answers make them relevant.
- **Constraint:** A validation rule that rejects impossible or out-of-range values at the point of entry.
- **Controlled vocabulary:** A fixed list of permitted answers, such as pass, review or fail, that prevents free-text drift.
- **Unique identifier:** A code that names each case once, such as a borehole_id, so records can be linked and audited.
- **Geotag:** A GPS coordinate attached to a record, useful for verification and maps but also personal data that needs care.
- **Media capture:** Photos, audio or video collected with a form, each requiring its own consent decision.
- **Sensor telemetry:** Automated machine readings, such as daily borehole yield and downtime, delivered without a person present.
- **Quality flag:** A system-generated category marking a sensor row as pass, review or fail, prompting human checks rather than replacing them.
- **Form versioning:** Controlled tracking of form changes so records can be interpreted against the exact version that captured them.

## 3. Core theory

### 1. The lifecycle starts with information needs, not software

Chapter c06 established that MEAL systems begin with decisions and information needs. Digital collection inherits that discipline. Before any tool is discussed, the team writes down what decision each field serves, who collects it, who reviews it and where it must land. Only then does form design begin, and only after form design does tool selection make sense. The reverse order produces a familiar failure: a well-configured platform collecting fields nobody uses, while the borehole downtime that Programme B managers actually decide on sits in a WhatsApp thread.

### 2. Tool choice is a managed trade-off

Tools should be compared against criteria the team defines: offline capture capability, licensing and data bundle costs, staff and partner skills, data protection features such as encryption and access control, export formats that fit the storage plan, version control, and the support ecosystem available in Nairobi, Marsabit and Lodwar. A tool that works brilliantly online but poorly offline fails Programme A’s constraint. A tool that cannot restrict who sees sensitive records fails c10 requirements before they begin. Whatever is chosen, one coherent collection architecture should serve the three grants rather than three incompatible systems, with differences documented where definitions genuinely differ.

### 3. Form design: skip logic, constraints, vocabularies and identifiers

Good forms make errors hard and corrections visible. Skip logic shows downtime questions only when a functionality question indicates a problem, keeping visits shorter and answers relevant. Constraints catch impossible values at entry: downtime_hours must fall between 0 and 24, yield_litres must be 0 or more, and a date must lie within the reporting window. Controlled vocabularies stop free-text drift: a quality field offers exactly pass, review and fail, mirroring the wash_sensors dataset. Unique identifiers such as borehole_id link each record to the case without exposing names. Every rule is documented, because a constraint nobody can explain becomes a work-around nobody reports.

### 4. GPS, media and the first line of data protection

Geotags verify that a borehole visit happened where claimed and power location maps, but coordinates are personal data in household contexts and must be collected only where a decision needs them. Media capture follows the same logic: a photo of a broken pump stand is useful evidence; a photo including identifiable people needs informed consent and careful storage. The minimisation principle from c10 starts here, at the form: capture the location once per borehole rather than per visit, restrict media to what the verification rule requires, and state in the consent script what is recorded and why.

### 5. Collecting in low-connectivity areas

Where 40 percent of target areas have unreliable connectivity, offline-first design is not optional. Completed records are stored on the device and forwarded when a connection appears, with a visible queue so enumerators know what has synced. Routines matter: attempt sync at known connectivity points, confirm record counts at handover, and carry a paper fallback protocol with a defined transcription and reconciliation step so paper and digital never silently diverge. Team leaders check the sync queue daily. A record that exists only on one phone is a record one theft or accident away from disappearing.

### 6. Sensors and the quality flag review workflow

Sensor data arrives without a person present, so quality checks must be designed into the pipeline. The wash_sensors dataset models this: for the 90 days from 1 July 2026, each of the 14 boreholes has daily rows with downtime_hours within 0 to 24 and yield_litres of 0 or more, and a quality_flag of pass, review or fail. Flags are prompts, not verdicts. A review row, 83 in this quarter, or a fail row, 29 in this quarter, triggers a duty officer to inspect the raw readings, contact the field team and record a resolution. Flag patterns also locate trouble: BH04 shows 11 review days in its 90, about 12.2 percent, a signal to check that sensor before trusting its trend. Downtime averages about 1.39 hours per day across the quarter, and mean yield is about 10,694 litres per day, but every such statistic inherits the quality of the flag handling behind it.

### 7. Testing, training and the path to storage

No form reaches the field untested. A small pilot with real collectors in one or two sites exposes broken skip logic, ambiguous wording and constraint friction, and each fix increments the form version. Training covers operation and ethics together: how the device stores records, what consent means for each question, how to refuse improper requests, and what to do when a participant declines. The data flow map then names every hop: device, sync server, validation checks, secure storage, dashboard, with an owner and a check at each hop. For Programme B’s 15-day dashboard deadline, PROVISIONAL in this simulation, the practical implication is that flag review and cleaning run continuously during the quarter, because they cannot be compressed into the final week.

## 4. Worked examples

Worked example 1: the sensor flag review workflow. Programme B’s quarter covers 1,260 daily rows across 14 boreholes. Flags split into 1,148 pass (91.1 percent), 83 review (6.6 percent) and 29 fail (2.3 percent), so 112 rows, or 8.9 percent, need human attention. The duty officer works through them weekly: for each review row, inspect the raw yield and downtime pattern; for each fail row, schedule a field check. BH04’s 11 review days, 12.2 percent of its quarter, prompt a sensor inspection rather than a silent average. The dashboard publishes mean downtime of 1.39 hours and mean yield of 10,694 litres per day alongside flag coverage, so readers know how much of the picture was machine-verified. Reviewing during the quarter, not at deadline, is what makes the 15-day turnaround feasible.

Worked example 2: a form specification for borehole visits. The form opens with borehole_id chosen from the controlled list of 14, then a functionality question. If the pump is not functional, skip logic reveals downtime_hours with a constraint of 0 to 24, and yield_litres carries a constraint of 0 or more. GPS is captured once at the borehole, not per household nearby. A photo of the pump is optional and only taken where consent has been given. Records queue offline and sync at the office connection each evening; the team leader reconciles queue counts at handover and logs any paper fallback for transcription. Every rule traces to a field in the wash_sensors data dictionary or a c10 protection requirement.

## 5. Diagram

![Accessible conceptual diagram for Digital Data Collection. The visual summarises the chapter framework; editable Mermaid source is in curriculum/mastery/diagrams/c09.mmd.](diagrams/c09.svg)

```mermaid
flowchart LR
  N[Information needs] --> T[Tool choice]
  T --> F[Design form and logic]
  F --> P[Pilot and revise]
  P --> R[Train collectors]
  R --> C[Collect offline queue]
  C --> S[Sync when connected]
  S --> Q[Review quality flags]
  Q --> X[Resolve exceptions]
  Q --> V[Validate and clean]
  V --> D[Secure storage]
  D --> U[Use within deadline]
  U -. feedback .-> N
```

## 6. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Categories typed as free text | No controlled vocabularies were defined in the form. | Offer fixed options such as pass, review and fail. |
| Impossible values reach reports | Constraints were skipped to speed up form building. | Enforce ranges such as downtime 0 to 24 at entry. |
| Records vanish in low-connectivity areas | The form was designed as if connectivity were constant. | Use offline-first capture, visible sync queues and a paper fallback protocol. |
| Sensor flags ignored until the deadline | No review workflow or owner was assigned. | Review flags weekly and record a resolution for each exception. |
| Every visit geotags people and homes | Location was collected because it was easy, not needed. | Capture coordinates once per borehole and justify each media field. |
| Two form versions mixed in one dataset | No version control after pilot fixes. | Increment versions, record them and interpret records against their version. |

## 7. Lab brief

Produce a digital data collection design pack for Programme B borehole monitoring. Include a form specification with identifiers, controlled vocabularies, skip logic and constraints aligned to the wash_sensors fields; a low-connectivity protocol covering offline capture, sync routines and paper fallback; a quality flag review workflow with named roles and resolution records; a pilot and training outline; and a data flow map from device to secure storage. Mark the 15-day dashboard deadline and any invented schedule as a PROVISIONAL simulation assumption.

## 8. Ethics and safeguards

All examples and organisations in this course are fictional. Use synthetic data only. Do not place real beneficiary information, identifiable complaints or safeguarding disclosures in routine MEAL trackers or learning exercises. MEAL staff do not investigate safeguarding allegations; follow the authorised survivor-centred referral pathway and restrict access to authorised personnel. Obtain informed consent before capturing media or location data, collect the minimum fields a decision requires, and secure devices with encryption and access controls rather than personal accounts. Do not expose people to retaliation through disaggregation or small-cell reporting. Report denominators alongside percentages and explain missing or flagged data. Do not claim causality beyond the strength of the design and evidence. Treat community knowledge with respect and agree how it may be documented, stored, interpreted and shared.

## 9. Checkpoint and next step

- [ ] I can explain the chapter concepts without relying on the acronym alone.
- [ ] I can produce the lab artefact and defend its assumptions.
- [ ] I can identify at least one limitation and explain how it affects a decision.
- [ ] I have checked the source links and recorded any version-sensitive requirements.

**Next:** c10. Complete the lab before moving on.

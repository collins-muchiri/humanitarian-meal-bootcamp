---
id: c10
title: "Data Management, Ethics and Protection"
level: "L1"
hours: 10
prerequisites:
  - c08
  - c09
outcomes:
  - "Map the data lifecycle for an MMT collection from planning to deletion, with an owner at every stage."
  - "Draft consent language and apply minimisation, pseudonymisation and access control to a real collection."
  - "Handle CFM category 5 records through safe referral without treating a referral as a closure."
  - "State the safeguarding referral boundary and justify why MEAL staff never investigate allegations."
  - "Describe a breach response plan and mark Kenya DPA 2019 and GDPR specifics as UNVERIFIED pending current-law checks."
verified_on: "2026-12-05"
sources:
  - "https://www.odpc.go.ke/"
  - "https://eur-lex.europa.eu/eli/reg/2016/679/oj"
  - "https://handbook.corehumanitarianstandard.org/en/chs/2024"
  - "https://spherestandards.org/handbook/"
  - "https://iatistandard.org/en/"
datasets_used:
  - cfm_log
gate: "G2"
---

# C10: Data Management, Ethics and Protection

## 1. Why this matters (MMT scenario)

MMT now runs digital forms and sensor feeds from c09, focus group recordings from c08, a household panel, and a complaint and feedback mechanism whose log holds 340 records across five categories. Two donor audits are due organisation-wide, so every file must be findable, traceable and access-controlled. More is at stake than tidiness. The synthetic cfm_log dataset models a protection boundary: category 5, the sensitive category, contains 42 records, every one of them with status referred and no closed date, and their narratives are withheld from the file entirely. A colleague who reports a 61.2 percent closure rate has quietly reclassified 42 safeguarding referrals as unresolved backlog; a referral is not a closure. Kenya’s Data Protection Act 2019 and the EU General Data Protection Regulation apply to organisations like MMT, but this course has not verified their exact provisions: every specific legal claim in this chapter is marked UNVERIFIED and must be checked against current law at use time. This chapter teaches the data lifecycle, consent, minimisation, secure storage, retention, the category 5 referral protocol and breach response as one operating system.

## 2. Definitions

- **Data lifecycle:** The managed stages of a collection: plan, collect, process, store, use and share, archive, and delete or destroy.
- **Data management plan:** A document that records what data exists, why it is collected, where it is stored, who may access it, how it is protected and when it is deleted.
- **Informed consent:** A voluntary, specific and understandable agreement to collect and use data for stated purposes, renewable when purposes change.
- **Data minimisation:** Collecting and keeping only the fields a defined decision requires, nothing more.
- **Personal data:** Any information that relates to an identifiable person, directly or in combination with other information.
- **Sensitive data:** Categories of personal data needing stricter handling because misuse can cause harm, such as safeguarding disclosures.
- **Pseudonymisation:** Replacing identifying details with codes while a key still exists, so re-identification remains possible.
- **Anonymisation:** Altering data so individuals can no longer be identified by any reasonably available means; true anonymity is hard to guarantee.
- **Access control:** Rules and technology that limit who can read, edit or export each dataset, recorded in an access matrix.
- **Retention schedule:** An agreed period after which each data class is archived or destroyed, set before collection begins.
- **Data breach:** Any event that exposes personal data to unauthorised access, loss, alteration or disclosure.
- **Referral:** The documented handover of a case to the authorised, survivor-centred response pathway; in cfm_log, a distinct status that is never counted as closed.

## 3. Core theory

### 1. The data lifecycle is a MEAL responsibility

Every collection MMT runs, from wash_sensors telemetry to FGD transcripts to the complaint log, moves through the same stages: plan what is needed and under what consent, collect the minimum, process and validate, store securely, use and share for stated purposes, archive what has lasting value, and delete on schedule. A data management plan records each stage: purpose, fields, storage location, access rules, retention and deletion. With two donor audits due, the test is simple: can a reviewer find the file, see who touched it and confirm it was lawfully and ethically collected? Unmanaged data is not neutral; it is a liability growing quietly in someone’s downloads folder.

### 2. Consent and lawful basis

Consent is informed, specific and voluntary: people understand what is collected, why, by whom, for how long, and what they may decline. Consent covers a purpose, so a transcript collected for programme learning cannot silently become a public case study without renewed agreement. Kenya’s Data Protection Act 2019 and the EU General Data Protection Regulation (GDPR) both frame obligations around lawful processing of personal data, with concepts such as lawful bases and data subject rights. UNVERIFIED: this course has not verified the exact provisions, thresholds or timelines of either law; verify current law at use time, starting from the Office of the Data Protection Commissioner in Kenya and the consolidated GDPR text. Do not invent clauses, deadlines or citations, and do not treat a training chapter as legal advice.

### 3. Minimisation, confidentiality and de-identification

Collecting less is the cheapest protection. Each field must earn its place against a decision, as c09 practised for GPS and media. Confidentiality then controls who can see what: the cfm_log dataset models this by keeping message_text generic and withholding category 5 narratives entirely, so the analytical file can be used for dashboards without exposing the people behind sensitive cases. De-identification has two levels: pseudonymisation, where codes like P01 stand in for identities but a key exists, and anonymisation, where identification is no longer reasonably possible, which is harder to guarantee than it sounds. Report aggregates carefully: 25 of 340 records, about 7.4 percent, have sex recorded as Not stated, and small-cell cuts can re-identify people even from aggregated tables.

### 4. Secure storage and access control

Secure storage means devices and servers are protected against loss and intrusion: encryption on devices and in transit, backups that are themselves protected, and a register of data assets so nothing lives only on one laptop. Access control assigns rights by role, recorded in an access matrix: an enumerator submits records, a MEAL officer validates them, a duty officer sees flagged sensor rows, and only named authorised roles see sensitive narratives. For audit readiness, the matrix and the register are themselves evidence: reviewers will ask who could export the household panel and why. Access is reviewed periodically and revoked promptly when roles change.

### 5. Retention, archiving and deletion

A retention schedule is agreed before collection, not negotiated after a breach. Each data class gets a period tied to its purpose and to donor contractual requirements, which must be verified against the signed agreement rather than assumed. At the end of the period, data is archived where it retains value, for example under a documented evaluation, or destroyed with a deletion record noting what was removed, when and by whom. Indefinite retention is not prudence; it is unmanaged risk. The same discipline applies to paper fallbacks from c09 and to recordings governed by the consent terms from c08.

### 6. Category 5 and the safeguarding referral boundary

The cfm_log dataset encodes MMT’s most important boundary. Of 340 records, 42 fall in category 5, the sensitive category. Every one of those 42 has status referred and a blank closed date, and their narratives are withheld from the dataset. The design lesson: a referral is not a closure. MEAL staff who receive a safeguarding disclosure do not investigate, verify, confront or mediate; they pause, follow the authorised survivor-centred referral pathway, hand the case to trained responders and restrict the record to authorised personnel. Counting referred cases as open backlog pressures staff to close cases that must never be closed by MEAL, so dashboards report the referral pipeline separately with its own responsible owner.

### 7. Breach response and cross-border transfer

When something goes wrong, speed and honesty limit harm. A breach plan names who is told first, who contains the incident, who assesses risk to affected people, who notifies the regulator and affected individuals where the law requires, and how lessons are recorded. Notification timelines and thresholds differ across laws and are UNVERIFIED here: verify current Kenyan and EU requirements at use time. Cross-border transfers deserve the same caution; before data leaves the country, check the current transfer rules rather than assuming a cloud region is safe. Publish data externally, for example under open standards such as IATI, only after minimisation and access review, because transparency and protection must be balanced deliberately.

## 4. Worked examples

Worked example 1: reporting the CFM pipeline honestly. The cfm_log quarter holds 340 records: 208 closed, 57 in progress, 33 open and 42 referred. A naive closure rate of 208 divided by 340, about 61.2 percent, mixes the referral pipeline into the denominator and implies safeguarding cases are stuck. The correct dashboard separates the 298 records in categories 1 to 4, of which 208 are closed, a closure rate of about 69.8 percent, from the 42 category 5 referrals, 12.4 percent of all records, each tracked by the response pathway with its own owner and status. The report states that category 5 narratives are withheld by design and that referral status is never counted as closure.

Worked example 2: consent to storage for FGD recordings. A Marsabit discussion recorded under c08 consent terms is transferred from the device the same day, pseudonymised into labels such as P01, and stored encrypted in the programme drive. The access matrix grants the original audio to exactly two named roles; transcripts follow the c08 translation protocol; quotations in reports stay anonymised and within the consented purpose. The retention schedule destroys the audio after transcription per the consent terms, a PROVISIONAL simulation assumption whose real period is set in the signed protocol, and keeps pseudonymised transcripts for the agreed analysis period with a deletion record at the end.

Worked example 3: a breach rehearsal. A staff laptop holding a household panel file of 800 rows for 400 households across 2 rounds, synthetic in training but treated as real, is stolen. The plan runs: report to the data protection lead within hours, contain by revoking access and assessing what was stored, assess harm to data subjects, notify the regulator and affected people where current law requires, with timelines UNVERIFIED and checked at use time, then fix the cause, device encryption becomes mandatory, and record the incident in the breach log for the donor audits.

## 5. Diagram

![Accessible conceptual diagram for Data Management, Ethics and Protection. The visual summarises the chapter framework; editable Mermaid source is in curriculum/mastery/diagrams/c10.mmd.](diagrams/c10.svg)

```mermaid
flowchart LR
  P[Plan data and consent] --> C[Collect minimum needed]
  C --> S[Store securely]
  S --> A[Control access]
  A --> U[Use and share safely]
  U --> R[Retain per schedule]
  R --> D[Delete or archive]
  S -. breach .-> B[Contain, assess, notify]
  U -. category 5 .-> F[Refer safely, never investigate]
  F -. tracked as referred .-> U
```

## 6. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Consent buried in a general programme sign-up sheet | Consent was treated as paperwork, not a purpose-specific agreement. | Write consent per collection and purpose, with renewal when purposes change. |
| Every field collected “just in case” | No minimisation test against decisions. | Keep a field only when a named decision or obligation requires it. |
| Category 5 cases closed to improve closure rates | Referral is misread as backlog. | Report referred cases separately; a referral is not a closure. |
| Safeguarding disclosure investigated by MEAL staff | The referral boundary was never trained. | Pause, refer through the survivor-centred pathway, restrict the record. |
| Files found on personal laptops during audit | No data register, encryption or access matrix. | Register assets, encrypt devices and assign role-based access. |
| Retention decided years after collection | No schedule existed at design time. | Set retention per data class before collection and log deletions. |

## 7. Lab brief

Build a data protection protocol pack for MMT. Include a data map across the three grants with fields, purposes and storage locations; consent language for each collection type; an access control matrix; a retention schedule with deletion records; the CFM category 5 handling protocol with the referral boundary; and a breach response plan. Mark every Kenya DPA 2019 and GDPR specific as UNVERIFIED with a note to verify current law at use time.

## 8. Ethics and safeguards

All examples and organisations in this course are fictional. Use synthetic data only. Do not place real beneficiary information, identifiable complaints or safeguarding disclosures in routine MEAL trackers or learning exercises. MEAL staff do not investigate safeguarding allegations; follow the authorised, survivor-centred referral pathway and restrict access to authorised personnel. Make participation voluntary and accessible, obtain specific informed consent, and collect the minimum data a decision requires. Do not expose people to retaliation through disaggregation or small-cell reporting. Report denominators alongside percentages and explain missing data. Do not claim causality beyond the strength of the design and evidence, and do not quote unverified legal provisions as fact. Treat community knowledge with respect and agree how it may be documented, stored, interpreted and shared.

## 9. Checkpoint and next step

- [ ] I can explain the chapter concepts without relying on the acronym alone.
- [ ] I can produce the lab artefact and defend its assumptions.
- [ ] I can identify at least one limitation and explain how it affects a decision.
- [ ] I have checked the source links and recorded any version-sensitive requirements.

**Next:** G2. Complete the lab before moving on.

# Real World Context

Project TUMAINI is synthetic by design, so participants can practise safely. This guide grounds the simulation in real humanitarian practice: real standards with real values, real data sources, and three facilitator-ready scenarios that mirror what a MEAL officer faces in an actual flood response. Use it before the boot camp for localisation, and during it whenever participants ask: how does this map to reality?

## 1. Real flood responses in East Africa: the TUMAINI analogue

Recurrent riverine flooding affects millions across East Africa, with major flood seasons in Kenya, Somalia, Ethiopia, South Sudan and Uganda. Kenya in particular experiences repeated flooding in the Lake Victoria basin, the Tana River basin and along the Nairobi rivers, causing displacement, damaged shelters, water point contamination and interrupted school and market access. A 12-week response supporting 600 households is a realistic county-level operation, typically run by a national NGO or INGO with two or three local partners, which is exactly the TUMAINI setup.

What that means in practice for a MEAL officer in a real response:

- Targeting disputes (inclusion and exclusion errors) are the most common complaint in the first weeks of cash assistance.
- Distribution days generate the sharpest data quality problems: duplicate beneficiary lists, changed phone numbers, households split across sites.
- Access can collapse without warning (roads cut by water, insecurity); monitoring plans must degrade gracefully.
- Cash assistance is delivered through mobile money in much of East Africa, which changes what monitoring data exists (transaction records versus self-reported receipt).
- Feedback channels include help desks at distribution sites, toll-free lines, community focal points and WhatsApp; all of them see non-response and trust problems that must be monitored.

## 2. Real standards with real values

These are the anchor values participants should know by heart. Verify against the current edition of each standard before teaching.

### Sphere minimum standards (WASH, shelter, food)

| Standard | Value | Use in TUMAINI |
|---|---|---|
| Basic survival water quantity | 15 litres per person per day (households can also carry water for animals and basic hygiene needs) | Compare with baseline_water_collection_time bands when discussing access burden |
| Distance to water point | Water point within 500 metres of the household | Use when designing PDM water access questions |
| Excreta facilities | Maximum 20 people per toilet where possible; 50 people per toilet acceptable as an initial phase value | Use when estimating WASH caseload coverage |
| Minimum covered floor area | 3.5 square metres per person in shelter | Use when assessing displacement site assumptions |
| Food energy requirement | About 2,100 kilocalories per person per day as a planning value | Use when discussing assistance adequacy |

### Core Humanitarian Standard (CHS), 2024 revision

The current CHS has nine commitments covering, in substance: appropriate and relevant support; timely and effective support; strengthening local capacities and responding to diversity; open communication and accessible information; meaningful participation; accessible complaints handling; learning and adaptation; professional conduct of staff and volunteers; and ethical, responsible use of resources. The 2024 revision restructures the standard and strengthens commitments on localisation, climate and environment. Teach commitments 4 to 6 (information, participation, complaints) as the accountability backbone for Day 02 and Day 14.

### IPC (Integrated Food Security Phase Classification)

Five phases: 1 minimal, 2 stressed, 3 crisis, 4 emergency, 5 catastrophe. Real responses use IPC to justify and size caseloads. In TUMAINI, participants can practise reading an IPC-like classification when debating whether the flood response is a Crisis or Emergency phase operation, which changes targeting ambition and monitoring intensity.

### OECD DAC evaluation criteria

Relevance, coherence, effectiveness, efficiency, impact, sustainability. Day 16 uses these to build the evaluation matrix. In real evaluations, remember that donors increasingly expect criterion-linked questions, not all six criteria treated equally.

## 3. Real data sources for extension exercises

All public, all aggregate. Never import real beneficiary-level data into TUMAINI exercises.

| Source | What it offers | Exercise fit |
|---|---|---|
| Humanitarian Data Exchange (HDX) | Curated humanitarian datasets by country, with licences | Day 03: secondary data review practice on a real flood-affected county |
| ReliefWeb | OCHA situation reports, flash updates | Day 03: building the context timeline for a real flood event |
| FEWS NET | Food security outlook monitoring with IPC-linked maps | Day 16: comparing simulated and real caseload logic |
| IPC portal | Country classification snapshots | Day 05: grounding the problem tree in a real classification |
| WFP VAM | Market and food security analysis, including MEB concepts | Day 06: indicator design around market prices |
| OCHA Centre for Humanitarian Data | Data responsibility guidance | Day 02 and Day 09: data responsibility practice |
| KoboToolbox support docs | Real form-building patterns and limitations | Day 09: real XLSForm techniques |

## 4. Real practice scenario A: setting the cash transfer value

Real practice: before cash distributions, the team runs a market assessment and calculates a Minimum Expenditure Basket (MEB): the cost of a household's basic monthly needs (food, water, soap, cooking fuel, transport). The transfer value is then set as a share of the MEB, debated against coverage, market functionality and budget.

Facilitator script (30 minutes, fits Day 06 or Day 07):

1. Give teams a fictional MEB table: food 5,400 shillings, water treatment 400, soap 350, fuel 900, transport 650. Total MEB: 7,700 shillings per household per month.
2. Present three candidate transfer values: 4,000 (about half the MEB), 7,700 (full MEB), 5,600 (about three quarters).
3. Teams must decide, then defend: what does each value imply for coverage, for market inflation risk, and for what satisfaction scores in PDM will look like?
4. Debrief: which decision data would you collect during PDM to check the value was right (assistance_adequacy exists in the TUMAINI PDM form exactly for this reason), and when would you adjust mid-response?

Real-world note: real responses revisit transfer values when prices move; monitoring market prices monthly is standard MEAL work, and is a good extension task for the indicator register.

## 5. Real practice scenario B: distribution day data chaos

Real practice: distribution days generate the messiest data. Lists go stale, households split, phones change, duplicates enter during registration and during PDM sampling.

Facilitator script (45 minutes, fits Day 11):

1. Show the raw PDM export (post_distribution_monitoring_raw.csv) and reveal that exact duplicates exist in the real TUMAINI file: submissions TUM-PDM-0015, TUM-PDM-0038 and TUM-PDM-0089 each appear twice.
2. Ask teams to build the cleaning rule before touching data: what is the rule, who approves it, what stays in the log?
3. Add a twist: one household_id appears in two different communities with different household sizes across submissions (TUM-BL-0120 appears with Maji A and Riverbend C; TUM-BL-0104 appears with Maji A and Kijani B). Is this a data error, a moved household, or a form logic failure? Decide the investigation, not just the fix.
4. Debrief: in a real response, which of these would you escalate to the distribution team within 24 hours, and why does preserving the raw file matter for audit?

Real-world note: in genuine cash responses, transaction records from the mobile money provider are the ground truth for receipt; self-report discrepancies between PDM and transaction data are a classic finding and a great advanced discussion point.

## 6. Real practice scenario C: a safeguarding disclosure inside feedback data

Real practice: feedback mechanisms surface sensitive concerns. In a real response, a help desk record or PDM interview can contain a hint of exploitation, abuse or family violence. MEAL officers are not investigators; their duty is safe routing.

Facilitator script (30 minutes, fits Day 14; keep the scenario fictional and non-graphic):

1. Present a fictional help desk log entry that hints at a protection concern (for example: a beneficiary reports being asked for something in return for being listed, without detail).
2. Teams route the case: who is notified, what is written down, what is never written down, what the complainant is told about confidentiality limits.
3. Check against the referral SOP: the case leaves the routine tracker, the log shows only that a referral happened (status: referred through approved pathway, exactly as the community_feedback_log.csv encodes it), and the dashboard shows counts only.
4. Debrief: why aggregation dashboards must never show case narratives, and what the CHS complaints commitment requires of the organisation.

Real-world note: the TUMAINI feedback dataset already models this correctly: sensitive cases carry status referred through approved pathway with an empty date_closed and follow-up required; that pattern is worth teaching explicitly.

## 7. Localising TUMAINI to your context

| TUMAINI element | Localisation move |
|---|---|
| Kijani District | Rename to a real flood-prone county or ward; keep community codes Maji A, Kijani B, Riverbend C so datasets keep working |
| Flood hazard | Swap to drought, conflict displacement or cholera response; datasets need only header remapping |
| Cash assistance | Switch to in-kind vouchers, or add mobile money transaction fields for advanced reconciliation exercises |
| Shillings | Change currency and re-scale the MEB exercise |
| Feedback channels | Replace suggestion box with the channels that actually exist locally (toll-free line, WhatsApp line, chiefs' baraza) |
| Referral pathway | Replace with the organisation's real safeguarding focal point structure; never teach a generic pathway where a real one exists |

## 8. Data responsibility in the real world

Point participants to the OCHA Centre for Humanitarian Data data responsibility guidance and to their own organisation's data protection policy. The three rules that matter most in daily MEAL work: minimise (collect only what a decision needs), restrict (sensitive cases never enter routine trackers), retain-and-delete on schedule (documented retention periods per field). The TUMAINI case study encodes these as professional safeguards; in real work they are obligations, not preferences.

## 9. How to check yourself against reality

Quick tests facilitators can run with teams at any point:

- The county test: would this indicator, threshold or channel make sense in a named real county response? Why or why not?
- The donor test: would this limitation statement survive a donor review? Would this target?
- The community test: could an affected person in the real context actually use this feedback channel and get an answer this month?
- The audit test: could you reproduce every cleaning decision from the log alone, six months later?

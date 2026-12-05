---
id: c16
title: "Impact Evaluation and Causal Inference"
level: "L3"
hours: 16
prerequisites:
  - c07
  - c11
  - c15
outcomes:
  - "Explain the counterfactual and classify common internal validity threats in an MMT-style household panel."
  - "Interpret the hh_panel difference-in-differences estimate of KES 1,510.69 with its HC1 standard error and confidence interval, including what the parallel trends assumption supports and limits."
  - "Choose among descriptive, before-after, comparison-group and difference-in-differences designs against stated decision needs."
  - "Write a causal design choice memo that separates what the design supports from what it cannot support."
verified_on: "2026-12-05"
sources:
  - "https://legalinstruments.oecd.org/public/doc/141/body-text.en.html"
  - "https://www.unevaluation.org/2016-Norms-and-Standards"
  - "https://handbook.corehumanitarianstandard.org/en/chs/2024"
  - "https://www.gida-global.org/care"
datasets_used:
  - hh_panel
gate: null
---

# C16: Impact Evaluation and Causal Inference

## 1. Why this matters (MMT scenario)

Programme A has been running its grazing-plan and governance package in conservancies across Marsabit and Laikipia. Household income appears to have risen in participating areas, and the donor now expects a defensible statement about what the programme achieved. The temptation is to quote the largest available number. The hh_panel dataset, a two-round panel of 400 synthetic households with treatment and comparison arms, shows why that temptation is dangerous: the treatment group's income rose by KES 1,821.19 between rounds, but the comparison group also rose by KES 310.50, and only the difference between those differences, KES 1,510.69, adjusts for background growth. A MEAL professional at level 3 must know what each design can and cannot claim, must test the assumptions behind any estimate, and must write conclusions that survive the two donor audits MMT is facing. Causal honesty is not timidity; it is what makes a claim usable.

## 2. Definitions

- **Counterfactual:** The unobserved state of treated units had they not received the treatment; every causal estimate is an attempt to approximate it.
- **Causal effect:** The difference between the observed outcome and the counterfactual outcome for the same units at the same time.
- **Internal validity:** The degree to which a design supports the claim that the intervention, not something else, produced the observed difference.
- **External validity:** The degree to which findings apply beyond the studied sites, periods and populations.
- **Selection bias:** Systematic differences between treated and comparison units that also affect the outcome and predate the intervention.
- **Confounding:** A factor that influences both participation and the outcome, distorting the estimated effect.
- **Parallel trends assumption:** The assumption that, absent treatment, treated and comparison groups would have followed the same outcome path over time.
- **Difference-in-differences:** A design that compares the change in an outcome between treated and comparison groups before and after an intervention.
- **Spillover:** Effects of the intervention on units in the comparison group or beyond the treated area, contaminating the contrast.
- **Attrition:** Loss of units between rounds of data collection; differential attrition between arms distorts comparisons.
- **Before-after comparison:** A design comparing treated units with their own past; it conflates programme effects with background change.
- **Design choice memo:** A short document recording the design chosen, the alternatives rejected, the assumptions and the claim the evidence can support.

## 3. Core theory

### 1. The counterfactual problem

The question "what did the programme change?" requires knowing what would have happened without it, which is never observed. Impact evaluation therefore organises comparisons so that a measured group stands in for the missing counterfactual. Each design is a different answer to the question "why do we believe this comparison group resembles what treated units would have become?" Random assignment answers it by construction, when feasible and ethical. Observational designs answer it with assumptions, and those assumptions, not the software, determine whether the estimate deserves the causal label. This is why the same number can be a legitimate effect estimate in one design and a biased artefact in another.

### 2. Internal validity threats in the MMT context

Selection: households that join conservancies early may differ in wealth, livestock holdings or mobility from later ones. Time-varying confounders: rainfall, market prices or insecurity could raise incomes in treated areas during the study window. Spillovers: a grazing plan in one conservancy shifts grazing pressure toward neighbouring areas, so comparison households there are no longer untreated. Attrition: mobile households are both hard to follow and likely affected by grazing restrictions; if they drop out more in one arm, the comparison distorts. Measurement: if enumerators or instruments change between rounds, the before-after gap mixes programme effect with measurement change. Each threat has an implication for the claim, and a design memo should name the threats that matter most in context rather than reciting the full list.

### 3. A ladder of designs

Descriptive designs describe states without comparison and support no causal claim. Before-after designs compare treated units with their own past and are inflated or deflated by background trends. Comparison-group designs compare treated and untreated units after the intervention and are threatened by selection. Difference-in-differences adds pre-intervention rounds and adjusts for fixed differences and shared trends, resting on the parallel trends assumption. Randomised designs rest on balance by construction, subject to ethics, feasibility, compliance and attrition. Moving up the ladder usually buys credibility at the cost of feasibility, budget and time. MMT's choice is not "what is the best design in the abstract" but "what design fits the decision, the schedule and the 7 percent MEAL ceiling".

### 4. Difference-in-differences with the hh_panel data

The hh_panel file has 800 rows: 400 households, each observed at baseline and endline, with 200 households per treatment by round cell. Synthetic county coverage is Marsabit and Laikipia, 400 rows each. Computed group means of income_kes, shown to two decimals, are: treatment baseline KES 8,144.34, treatment endline KES 9,965.52, comparison baseline KES 8,317.77, comparison endline KES 8,628.27. Changes computed on the unrounded file values are KES 1,821.19 for the treatment group and KES 310.50 for the comparison group, so the difference-in-differences is KES 1,510.69. The recomputed estimate with HC1 robust standard errors gives SE KES 233.02 and a 95 percent confidence interval of KES 1,053.97 to 1,967.41.

### 5. The parallel trends assumption and its checks

A difference-in-differences estimate is only as good as the parallel trends assumption: absent the programme, treated and comparison incomes would have moved together. This assumption cannot be verified directly, because the counterfactual path of the treated group is unobserved. What the team can do is check its plausibility: examine pre-intervention trends across multiple rounds, test placebo outcomes the programme should not affect, and compare placebo timings where treatment had not yet started. In the two-round hh_panel exercise, no pre-treatment trend can be examined, which itself is a limitation to state: with only one pre-period, the assumption is an assumption, not a finding. Any report should carry the sentence that DiD estimates are only as good as the parallel trends assumption, and it should mean it.

### 6. Spillovers and equilibrium effects

Rangeland management is a commons problem, which makes spillovers structural rather than marginal. If a conservancy's seasonal grazing plan reduces pressure on its plots, herders may redirect stock to adjacent comparison areas, moving the comparison group's outcome in the same direction as treatment. Contamination of that kind typically pushes a difference-in-differences estimate toward zero, so a small or null estimate can mean "the programme did not work" or "the comparison absorbed the effect". Distinguishing the two requires recording where comparison households graze, monitoring cross-boundary movement, and being honest that the estimate captures the programme effect net of contamination rather than the total effect on the landscape.

### 7. From estimate to decision

An estimate of KES 1,510.69 with a confidence interval of KES 1,053.97 to 1,967.41 is a claim about an average over this sample, this period and this outcome. Reporting duties follow: state the design and its assumption, report the standard error and interval, avoid treating a point estimate as a promise, disaggregate where the design supports it, for example the treatment endline cell holds 200 households of which 40 are female-headed, and resist extrapolating to counties or years outside the data. External validity is an argument, not a default: it must explain why target sites resemble the studied ones in the respects that matter. The design choice memo exists precisely to put these judgements on paper before findings become politically loaded.

## 4. Worked examples

Worked example 1: the design arithmetic. Using the hh_panel group means, a colleague claims the programme raised incomes by KES 1,821.19, the treatment group's own change. The comparison group's change of KES 310.50 shows that background growth accounts for KES 310.50 of that movement, so the design-adjusted estimate is KES 1,821.19 minus KES 310.50, which equals KES 1,510.69. A second colleague, comparing only endline levels, claims KES 1,337.25, which wrongly deducts the pre-existing KES 173.44 baseline level gap between arms (1,337.25 plus 173.44 returns the DiD of 1,510.69). The defensible headline is the DiD estimate with its uncertainty: KES 1,510.69, HC1 robust SE KES 233.02, 95 percent CI KES 1,053.97 to KES 1,967.41, under the parallel trends assumption.

Worked example 2: the design choice memo. Decision: whether to expand the grazing-plan package to two additional conservancies in 2028 (PROVISIONAL simulation assumption). Options considered: before-after on treated conservancies, rejected because rainfall and market trends inflate the change; endline-only comparison, rejected because conservancy selection correlates with geography; DiD on the existing panel, chosen subject to a pre-trends check if an earlier monitoring round becomes available, and to a spillover risk note because grazing pressure crosses conservancy boundaries. Claim stated in the memo: "Under the parallel trends assumption and absent spillover contamination, the package is associated with KES 1,510.69 higher household income per year on the studied sample; the design does not license landscape-wide impact claims." The memo also records what evidence would change the judgement: a violated pre-trend, large cross-boundary grazing shifts, or differential attrition above a stated threshold.

## 5. Diagram

![Accessible conceptual diagram for Impact Evaluation and Causal Inference. The visual summarises the design choice path; editable Mermaid source is in curriculum/mastery/diagrams/c16.mmd.](diagrams/c16.svg)

```mermaid
flowchart TD
  Q[State the decision question] --> R{Randomisation possible and ethical}
  R -->|Yes| RE[Randomised design]
  R -->|No| P{Credible comparison group}
  P -->|Yes| T{Pre-trend data available}
  T -->|Yes| D[Difference-in-differences]
  T -->|No| C[Comparison group with caution]
  P -->|No| B[Before-after is not causal]
  RE --> A[Test assumptions and report limits]
  D --> A
  C --> A
  B --> A
  A --> L[Claim only what the design supports]
```

## 6. Common failures

| Symptom | Cause | Fix |
|---|---|---|
| Before-after change reported as programme effect | Background growth is attributed to the programme. | Use the comparison group's change to adjust the estimate. |
| Parallel trends asserted without evidence | The assumption was never examined. | Check pre-trends, placebo outcomes and timings; state the limit. |
| Comparison households graze inside treated areas | Spillover contaminates the contrast. | Map grazing movement and interpret the estimate net of contamination. |
| Mobile households drop out of one arm | Differential attrition distorts the panel. | Track attrition by arm and reason, and bound its effect. |
| Point estimate quoted as a guarantee | Uncertainty and sample limits are dropped. | Report the SE and CI and the population the estimate covers. |
| Findings generalised to all rangelands | External validity was never argued. | Write the resemblance argument or limit the claim to studied sites. |

## 7. Lab brief

Write a causal design choice memo for the MMT Programme A income question using the hh_panel dataset. Recompute or verify the group means, the before-after change, the after-only gap and the difference-in-differences of KES 1,510.69 with HC1 robust SE KES 233.02 and 95 percent CI KES 1,053.97 to KES 1,967.41. Name the internal validity threats that matter in this context, state the parallel trends assumption and the checks possible with two rounds, and specify exactly what the design supports and what it does not.

## 8. Ethics and safeguards

All examples and organisations in this course are fictional. Use synthetic data only. Do not place real beneficiary information, identifiable complaints or safeguarding disclosures in routine MEAL trackers or learning exercises. MEAL staff do not investigate safeguarding allegations. Follow the organisation's authorised, survivor-centred referral pathway and restrict access to authorised personnel. In impact evaluation, ethics extends to consent for repeated contact with panel households, minimisation of sensitive identifiers, and data protection obligations under the Kenya Data Protection Act 2019 and, where relevant, GDPR (UNVERIFIED; verify current law at use time, with the ODPC as entry point). Collect sex-disaggregated data for equity without exposing small groups to retaliation. Apply respect for community data governance consistent with the CARE Principles for Indigenous Data Governance (UNVERIFIED; verify current guidance at use time), and involve communities in how findings are shared. Make participation voluntary and accessible. Do not claim causality beyond the strength of the design and evidence.

## 9. Checkpoint and next step

- [ ] I can explain the chapter concepts without relying on the acronym alone.
- [ ] I can produce the lab artefact and defend its assumptions.
- [ ] I can identify at least one limitation and explain how it affects a decision.
- [ ] I have checked the source links and recorded any version-sensitive requirements.

**Next:** c17. Complete the lab before moving on.

# G4: Evaluator Gate

## Purpose

Demonstrate that you can commission, design and judge an evaluation at master's level for MMT Programme A. G4 assesses the relationship between the evaluation terms of reference and management plan, the causal design choice, the theory-based and participatory evaluation plan, and the value for money analysis. It is a performance assessment, not a recall quiz: every artefact must make a defensible claim that matches its evidence.

## Scenario facts

MMT is a fictional Kenyan NGO with HQ in Nairobi and field offices in Marsabit and Lodwar. Programme A is Rangelands and Conservancy Livelihoods in Marsabit and Laikipia. Its simulation grant is EUR 2.4 million for 2026-2029. The MEAL budget ceiling is 7 percent, equivalent to EUR 168,000, covering routine monitoring and any evaluation activity. The scenario includes 40 percent of target areas with unreliable connectivity, two donor audits due organisation-wide, politically sensitive county relationships and low female representation in conservancy committees. The synthetic hh_panel dataset is a two-round panel of 400 households with 200 households per treatment by round cell. The synthetic scouts_assessments dataset holds 120 unique trainees. The synthetic fgd_transcripts folder holds six transcripts, three in English and three in Swahili.

## Required submissions

1. **Evaluation ToR and management plan (c15):** purpose with named users and uses, scope, evaluation questions grouped under the six OECD DAC criteria described in plain language, methods and constraints, deliverables, budget note fitting the EUR 168,000 ceiling, ethics and safeguarding requirements, reference group, conflict-of-interest handling, inception report discipline, quality assurance steps and a management response template with owners and dates.
2. **Causal design choice memo (c16):** the design chosen for the household income question, verification of the group means and the difference-in-differences of KES 1,510.69 with HC1 robust SE KES 233.02 and 95 percent CI KES 1,053.97 to 1,967.41, named internal validity threats in the commons context, the parallel trends assumption and possible checks, rejected alternatives with reasons, and the exact claim the design supports with its falsifiers.
3. **Theory-based and participatory evaluation plan (c17):** one Programme A pathway tested with contribution analysis logic, link-by-link evidence sources including the fgd_transcripts, specified process tracing tests with failure meanings, rival explanations with confidence judgements, participatory components that shift real decisions, and a story process with documented selection reasons and consent rules.
4. **Value for money analysis (c18):** ingredient-based cost model with labelled assumptions, cost per trainee started and cost per certified scout using the certified denominator, cost per outcome built on the DiD result with its caveats carried forward, equity disaggregation, a marginal-cost discussion, and a four-E judgement with comparators and limits.
5. **Evaluator judgement note:** 500-800 words integrating the four artefacts: what can be claimed, what cannot, how independence and ethics are protected, how communities will hear the results, and what evidence would change the judgement.

## Canonical Programme A results

| Level | Result and indicator | Baseline | Target |
|---|---|---:|---:|
| Impact | Percentage of households with acceptable Food Consumption Score in lean season | 41% | 60% |
| Outcome 1 | Percentage of monitored plots meeting recovery threshold | 22% | 55% |
| Outcome 2 | Percentage of members reporting transparent conservancy revenue distribution | 34% | 75% |
| Output 1.1 | Conservancies with approved and enforced seasonal grazing plans | 0 | 8 |
| Output 1.2 | Scouts scoring at least 80% on field competency test | 0 | 120 |
| Output 2.1 | Conservancies publishing quarterly revenue postings | 0 | 8 |

The recovery threshold is a programme convention for this simulation, not a universal ecological standard: a plot qualifies only when bare ground is below 20 percent AND perennial grass cover is at least 35 percent, measured by line-point intercept using 3 transects x 100 points per plot.

## Canonical evaluation figures

| Item | Value |
|---|---|
| MEAL budget ceiling | EUR 168,000 (7 percent of EUR 2.4 million) |
| hh_panel design | 800 rows, 400 households, 2 rounds, 200 per treatment x round cell |
| Difference-in-differences on income_kes | KES 1,510.69 |
| HC1 robust standard error | KES 233.02 |
| 95 percent confidence interval | KES 1,053.97 to KES 1,967.41 |
| Scouts certification rule | score at least 80 AND attendance at least 80 percent |
| Certified trainees in synthetic data | 47 of 120 (11 of 30 female; 36 of 90 male) |
| Transcripts | 6 synthetic FGDs: 3 English, 3 Swahili |

A difference-in-differences estimate is only as good as the parallel trends assumption. Any statement in your pack that treats the estimate as proof, or that quotes the before-after change of KES 1,821.19 as the effect, fails the gate. Invented financial figures must be labelled PROVISIONAL simulation assumptions; verify current versions of UNEG norms, OECD DAC definitions and donor value for money frameworks at use time rather than quoting from memory.

## Assessment rubric

| Criterion | Weight | Pass evidence |
|---|---:|---|
| ToR quality and evaluation management | 20% | Purpose, users, uses, criteria-mapped questions, budget fit and management response machinery are complete and coherent. |
| Design-claim fit and assumption honesty | 25% | The design memo matches the claim to the design; DiD figures are verified and caveats are carried, not recited. |
| Theory-based and participatory rigour | 20% | Contribution logic tests links and rivals before conclusions; participation shifts decisions and selection reasons are documented. |
| Value for money analysis quality | 20% | Denominators are defended, assumptions labelled, caveats travel with the outcome ratio, and all four Es are judged. |
| Ethics, independence and equity | 10% | Conflict-of-interest safeguards, safeguarding boundary, consent and equity disaggregation are explicit and workable. |
| Communication and auditability | 5% | Artefacts are clear, traceable and usable by a reviewer, including a community-facing product. |

**Pass rule:** 70 percent overall AND no critical failure. Critical failures are: a causal claim that exceeds the design; invented or misattributed DAC criteria definitions; no independence or conflict-of-interest safeguard; value for money judged on cost alone; or invented financial figures presented without PROVISIONAL labels.

## Reviewer questions

- What evidence would cause you to abandon the parallel trends claim, and is that falsifier stated in the memo?
- Which DAC criterion is hardest to answer with existing MMT evidence, and what would you commission to close the gap?
- How do you protect independence given the two donor audits and the politically sensitive county relationships?
- Who is missing from your participatory design, and what does their absence cost the findings?
- What does the cost per certified scout figure hide, and which comparator would make it meaningful?
- If management rejects your main recommendation, what happens next and who owns it?

## Submission checklist

- [ ] All five artefacts are submitted.
- [ ] Evaluation questions map to all six DAC criteria described in plain language.
- [ ] DiD figures match the canonical numbers and carry the parallel trends caveat.
- [ ] The theory-based plan specifies tests before results and treats rivals seriously.
- [ ] Cost denominators are defended and every invented figure is labelled PROVISIONAL.
- [ ] Certification counts use the score AND attendance rule.
- [ ] Ethics, safeguarding boundary, consent and equity disaggregation are explicit.
- [ ] The judgement note states what would change your judgement.
- [ ] Version, author and review date are recorded.

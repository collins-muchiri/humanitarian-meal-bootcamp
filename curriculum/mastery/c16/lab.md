# Lab C16: Causal Design Choice Memo

## Purpose

Write a causal design choice memo for the MMT Programme A income question using the hh_panel dataset. Recompute or verify the group means, the before-after change, the after-only gap and the difference-in-differences of KES 1,510.69 with HC1 robust SE KES 233.02 and 95 percent CI KES 1,053.97 to KES 1,967.41. Name the internal validity threats that matter in this context, state the parallel trends assumption and the checks possible with two rounds, and specify exactly what the design supports and what it does not.

## Materials

- tools/data/mmt/hh_panel.csv and its data dictionary (fully synthetic training data).
- Spreadsheet or statistical tool of your choice; a paper-and-pencil calculation is acceptable.
- The c16 notes and the c16 source links.

## Steps

1. State the decision the memo serves, for example the 2028 expansion decision, and mark any invented scheduling details as PROVISIONAL simulation assumptions.
2. Compute means of income_kes by treatment and round, the before-after change, the after-only gap and the DiD; confirm your DiD matches KES 1,510.69.
3. Record the uncertainty statement: HC1 robust SE KES 233.02 and 95 percent CI KES 1,053.97 to KES 1,967.41, and write one sentence interpreting it.
4. List the internal validity threats that matter here (selection, time-varying confounders, spillovers, attrition, measurement) and say in one line each why it matters in the MMT commons context.
5. Write the parallel trends section: what the assumption claims, why it cannot be verified directly, and which checks are possible or impossible with two rounds.
6. Draft the claim paragraph: the design supports an association of KES 1,510.69 per year on the studied sample under the assumption; it does not license landscape-wide impact claims.
7. Close with falsifiers: the evidence that would change the judgement, and the alternatives you rejected with reasons.

## Acceptance criteria

- All four design figures are correct and reconciled to one another.
- The parallel trends assumption is stated, and the two-round limitation is explicit.
- Spillover and attrition threats are discussed in MMT context, not recited generically.
- The claim sentence contains no causal overclaim and names the population and period covered.
- Rejected designs carry reasons tied to the scenario.
- Any invented context detail is labelled PROVISIONAL.

## Reset steps

1. Start a fresh memo file from the chapter headings.
2. Remove previous computations and keep only the dataset path and canonical figures.
3. Recompute from the raw rows rather than editing the old answer sheet.
4. Compare the new memo against the acceptance criteria.

## Submission

Submit the memo, a 150-250 word rationale explaining your design choice and the limits you imposed on the claim, and a short list of unresolved questions.

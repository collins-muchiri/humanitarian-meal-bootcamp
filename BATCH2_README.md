# MEAL Mastery Batch 2: Chapters c01-c04 and G1

This package contains the first four L0 chapters and the G1 results architecture gate. It is designed to be copied into the existing `humanitarian-meal-bootcamp` repository without replacing TUMAINI content.

## Files

- `curriculum/mastery/c01..c04/notes.md`: lecture notes with required nine-section structure and frontmatter.
- `curriculum/mastery/c01..c04/lab.md`: expanded lab briefs and reset instructions.
- `curriculum/mastery/c01..c04/quiz.json`: 11 questions per chapter, with explanations and source URLs.
- `curriculum/mastery/diagrams/c01..c04.mmd`: editable Mermaid source diagrams.
- `website/mastery/diagrams/c01..c04.svg`: accessible, low-bandwidth SVG diagrams referenced by the notes pages.
- `assessments/gates/G1/G1-brief.md`: integrated gate assignment.
- `assessments/gates/G1/G1-rubric.json`: machine-readable rubric and critical failures.

## Apply

Extract the ZIP at the repository root. Do not replace existing files. This batch adds only new files.

## Verify

Run the existing infrastructure validator, then inspect the four chapter folders and gate package. If the batch 1 validator expects all 24 chapters to exist, use its infrastructure-only mode.

```powershell
python scripts/mastery/validate_mastery.py --phase infrastructure
python -m json.tool curriculum/mastery/c01/quiz.json > $null
python -m json.tool curriculum/mastery/c02/quiz.json > $null
python -m json.tool curriculum/mastery/c03/quiz.json > $null
python -m json.tool curriculum/mastery/c04/quiz.json > $null
python -m json.tool assessments/gates/G1/G1-rubric.json > $null
```

## Editorial notes

- The course source assigns 5, 5, 6 and 6 hours to c01-c04.
- All examples are fictional MMT scenario data.
- The calendar in c02 clearly labels invented reporting dates as provisional simulation assumptions because signed grant schedules were not supplied.
- The ecological threshold in c03 and c04 is a programme convention, not a universal ecological standard.
- The source URLs include the official CHS 2024 handbook, OECD results-chain guidance, OECD Paris Declaration text, UNEG and AfrEA. Confirm institutional pages remain current before reuse.
- No em dash or en dash characters are used in authored files.
- No existing TUMAINI file is modified by this batch.

## Next batch

Batch 3 covers c05-c07: indicators and PIRS, MEAL system design and budgeting, and quantitative methods and sampling.

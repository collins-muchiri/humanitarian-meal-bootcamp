# KoboToolbox Practical Exercise

## Objective

Build, test and deploy a synthetic household monitoring form in a dedicated training project.

## Preparation

- Create or access a KoboToolbox training account.
- Use the supplied XLSForm workbook.
- Review the survey, choices and settings worksheets.
- Check question names, response lists, relevance logic and constraints.
- Confirm consent wording and data minimisation.
- Do not collect real beneficiary information during this exercise.

## Test sequence

1. Upload the XLSForm to a training project.
2. Preview the form on a desktop and mobile screen.
3. Test every question path, including relevant and irrelevant branches.
4. Submit at least five synthetic records.
5. Test required fields and validation constraints.
6. Test offline collection using the appropriate supported client.
7. Synchronise submissions when connectivity is restored.
8. Export the data and compare it with the test records.
9. Record defects and corrections.

## Completion evidence

Submit the XLSForm, test log, synthetic submissions and a short reflection on form usability, data minimisation and offline operation.


## Portable XLSForm source files

The workbook structure is also published as three CSV source sheets for transparency and rebuilds:

- [survey.csv](xlsform_source/survey.csv)
- [choices.csv](xlsform_source/choices.csv)
- [settings.csv](xlsform_source/settings.csv)

To rebuild the XLSForm workbook, create an Excel workbook with three worksheets named exactly `survey`, `choices` and `settings`. Copy the corresponding CSV contents into each worksheet, keeping the first row as column headings. Save as an `.xlsx` file, then upload it to KoboToolbox and complete the test sequence above. The CSV files are source material and are not themselves a deployable XLSForm workbook.

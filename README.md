# Repeat drainage after surgery for odontogenic infection

## Reproduce the 14 December 2026 university follow-up

1. Extract `Repeat_drainage_inputs.xlsx` from Online_Resource_2_14Dec_C.zip. The seven-figure workbook from the earlier analysis is incompatible.
2. Open `Repeat_drainage_from_Excel.ipynb` in Google Colab, run all cells and select the workbook when prompted.
3. Download the results ZIP. It contains eight figures, numerical tables and a manifest of software versions and checksums.

The reference analysis estimates median underlying cohort risk using a binomial random-effects model. It combines one definite and nine probable series. Only the definite series explicitly documents unplanned repeat drainage before discharge. Study selection and verification remain incomplete. The sensitivity analyses are exploratory.

Revision C covers all 13 flagged proceedings collections. Twenty-nine articles remain open. The dental attribution bounds and conditional clinic scenario are separate from the reference model.

The tested run used Python 3.12.14, NumPy 2.5.5, SciPy 1.18.1, Matplotlib 3.11.2 and openpyxl 3.1.5. Input workbook SHA-256 is `e1934a220d3b36ba9fc6e4e03dde0aa57a87c7f50bbc5eee1f139b7e3f47af45`.

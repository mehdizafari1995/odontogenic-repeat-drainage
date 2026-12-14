# Repeat drainage after surgery for odontogenic infection

## Reproduce the 14 December 2026 analysis

1. Extract `Repeat_drainage_inputs.xlsx` from Online_Resource_2_14Dec.zip. The seven-figure workbook from the earlier analysis is incompatible.
2. Open `Repeat_drainage_from_Excel.ipynb` in Google Colab, run all cells and select the workbook when prompted.
3. Download the results ZIP. It contains eight figures, numerical tables and a manifest of software versions and checksums.

The reference analysis estimates median underlying cohort risk using a binomial random-effects model. It combines one definite and eight probable series. Only the definite series explicitly documents unplanned repeat drainage before discharge. Study selection and verification remain incomplete. The sensitivity analyses are exploratory.

The tested run used Python 3.12.14, NumPy 2.5.5, SciPy 1.18.1, Matplotlib 3.11.2 and openpyxl 3.1.5. Input workbook SHA-256 is `f75a99afcb4d96d2df6cfff7a8e6ff84341d6662a94803477bbdcca89cea5e62`.

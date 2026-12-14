# Repeat drainage after surgery for odontogenic infection

## Reproduce the 14 December 2026 university follow-up

1. Extract `Repeat_drainage_inputs.xlsx` from Online_Resource_2_14Dec_B.zip. The seven-figure workbook from the earlier analysis is incompatible.
2. Open `Repeat_drainage_from_Excel.ipynb` in Google Colab, run all cells and select the workbook when prompted.
3. Download the results ZIP. It contains eight figures, numerical tables and a manifest of software versions and checksums.

The reference analysis estimates median underlying cohort risk using a binomial random-effects model. It combines one definite and nine probable series. Only the definite series explicitly documents unplanned repeat drainage before discharge. Study selection and verification remain incomplete. The sensitivity analyses are exploratory.

The tested run used Python 3.12.14, NumPy 2.5.5, SciPy 1.18.1, Matplotlib 3.11.2 and openpyxl 3.1.5. Input workbook SHA-256 is `907acc019bbdd2b2b1e0c81f772e20a4bfd3dc395ff017ce16fe0623888e20d1`.

The university_sensitivity.csv output tests uncertain timing, additional incisions, selected washouts and separate recruitment periods at KAT. The patient sums must not be combined across scenarios.

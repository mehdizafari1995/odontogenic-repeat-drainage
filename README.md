# Repeat drainage after surgery for odontogenic infection

This repository contains the Google Colab notebook used in the systematic review of unplanned repeat drainage during the index admission. Its input is an Excel workbook of aggregate study data supplied in the manuscript's Online Resource 2.

## Reproduce the analysis

1. Extract `Repeat_drainage_inputs.xlsx` from Online Resource 2.
2. Open `Repeat_drainage_from_Excel.ipynb` in Google Colab and run all cells.
3. Upload the Excel workbook when prompted. At the end of the run, download the results archive.

The notebook fits a binomial random-effects model, evaluates endpoint definitions and possible cohort overlap, and generates seven figures in PDF, SVG and PNG formats, six CSV tables and a checksum manifest. The model estimates the median underlying cohort risk. Results also include profile-likelihood confidence intervals and an approximate prediction interval.

The archived run used Python 3.13.18, NumPy 2.4.6, SciPy 1.16.3, Matplotlib 3.10.0 and openpyxl 3.1.5.

Validated input workbook SHA-256: `bff7e45068c2f085bd6c4dc1bdd941651788fc8d1fd05029693942052e0a7a5e`.

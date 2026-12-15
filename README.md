# Repeat drainage after surgery for odontogenic infection

## Reproduce the 14 December 2026 university follow-up

1. Extract `Repeat_drainage_inputs.xlsx` from Online_Resource_2_14Dec_H.zip. The seven-figure workbook from the earlier analysis is incompatible.
2. Open `Repeat_drainage_from_Excel.ipynb` in Google Colab, run all cells and select the workbook when prompted.
3. Download the results ZIP. It contains eight figures, numerical tables and a manifest of software versions and checksums.

The reference analysis estimates median underlying cohort risk using a binomial random-effects model. It combines one definite and nine probable series. Only the definite series explicitly documents unplanned repeat drainage before discharge. Study selection and verification remain incomplete. The sensitivity analyses are exploratory.

Revision H covers all 13 flagged proceedings collections. The December register separates 17 unretrieved reports from eligibility exclusions. The 11 unretrieved reports in the earlier round are listed separately. One provisional exclusion uses secondary evidence. The chicago_count_sensitivity.csv table compares the reported event count with the integer implied by the printed percentage in four alternative models. The extended_omissions.csv table contains 32 exploratory cohort selections. Its range measures sensitivity to study selection and cannot establish patient identity. The dental attribution bounds and conditional clinic scenario are separate from the reference model.

The exploratory `adelaide_substitution.csv` replaces Han with a separate ICU series under two hypothetical initial drainage denominators. These scenarios change the population and cannot confirm patient overlap.

The Procedure audit sheet links all nine probable reports to their sources and verifies the counts used for the two post hoc analyses in `procedure_audit.csv`. The stricter definition requires described drainage or incision. The second analysis also omits the Thai series. Neither establishes unplanned status or timing.

For the additional comparisons in S19, run `python overlap_audit.py Repeat_drainage_figures_92bd71d9e0.zip` from the directory containing the script and the notebook results ZIP. In Colab, upload the script to the working directory and prefix that command with `!`. The three CSV files give cohort membership, paired contrasts and their ranges. The contrasts reuse the same 32 model fits. No inference about individual patient identity follows from the code check. The workbook and notebook are unchanged from revision G.

The tested run used Python 3.12.14, NumPy 2.5.5, SciPy 1.18.1, Matplotlib 3.11.2 and openpyxl 3.1.5. Input workbook SHA-256 is `92bd71d9e050220bda8e543699f86b1ed6596c81e4fc8971ca6140ba05e2b50d`.

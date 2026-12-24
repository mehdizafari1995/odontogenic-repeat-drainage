# Further surgery after drainage of odontogenic infections

Reproducible analyses of published aggregate cohorts. These files accompany a systematic review in preparation. The decision record retained all 15 recommendations. All three authors participated in AI-assisted checks of the available sources for the 15 decisions. Source access varied. These checks do not establish independent duplicate extraction. See Reassessment/Final_decisions.csv in the article supplement. These statuses do not establish independent human verification.

## Reproduce the review

1. Open [the notebook](https://colab.research.google.com/github/mehdizafari1995/odontogenic-repeat-drainage/blob/main/Repeat_drainage_from_Excel.ipynb) in Google Colab and choose **Run all**.
2. At the prompt upload `Repeat_drainage_inputs.xlsx` from this repository. The workbook is a frozen extraction snapshot. The notebook applies subsequent screening amendments including the supplementary search and the endpoint reassessment, without overwriting the input.
3. Download the generated ZIP containing eight figures, numerical outputs, the screening update and checksums. Locally the notebook reads the workbook from the working directory. The tested Python version is 3.12.14. Package versions are in `requirements.txt`.
4. Run `python overlap_audit.py path/to/output.zip` to check membership and paired contrasts, and `python numerical_check.py` in the workbook directory to check 38 fits and the two-stage model with separate numerical methods.

## Reassessment of reported treatment failure

The frozen workbook preserves the earlier eligibility flags. Use the notebook with this exact workbook to obtain current classifications, appraisal and model membership. The revised analysis includes Christensen (25/223) and Chadha (6/150) as probable further surgery for infection. The clinical link is based on the authors’ interpretation of treatment failure at report level. Timing and planned status remain uncertain. The New Orleans reports are alternatives and must not be counted together in overlapping periods.

The median cohort risk is 6.15% (profile 95% CI 4.07–8.93%, 120 affected patients among 1,929 in 12 cohorts). Only Han explicitly documented unplanned repeat drainage before discharge. The seven cohorts describing drainage or incision give 5.21%. See table3.csv for the previous ten cohorts, each addition and the remaining sensitivities. The eight combinations in reassessment_scenarios.csv include hypothetical use of the Aditya abstract. That report remains unretrieved. No abstract-only count enters the reference fit.

The analyses are post hoc. Recalculating the models does not establish clinical eligibility or patient independence.

Input SHA-256: `92bd71d9e050220bda8e543699f86b1ed6596c81e4fc8971ca6140ba05e2b50d`

## Figure provenance and computational checks

OpenAI Codex assisted with screening, extraction, analysis and writing the Python code that plots the eight figures. The notebook uses aggregate data and programmatic plotting. Figure 1 distinguishes previously screened records from changes in eligibility. The export cell compares Figure 2 counts with the input cohorts, checks exact binomial intervals using SciPy, reconciles totals with Table 3 and checks strict cohort membership. The original workbook's historical labels are preserved for audit. Source interpretation, shared patients, planned status and timing cannot be validated by these tests.

## Statistical and figure verification

Python code in the Google Colab notebook generates Figures 1–4 and S1–S4 from aggregate data. The archived verification run used local Python. OpenAI Codex assisted with code and analysis. These checks cannot establish clinical eligibility, source interpretation or human oversight.

See verification_results.txt for findings. Online Resource 2 stores numerical_verification.csv and reml_verification.csv under Verification/. In a fresh working directory install requirements.txt and audit_requirements.txt. Run the notebook first and substitute your exported ZIP for notebook_output.zip.

    python numerical_check.py
    python overlap_audit.py notebook_output.zip
    python verify_figures.py ESM_2.zip notebook_output.zip

The first two commands work with the repository and the notebook export alone. The third compares the export to the article supplement, supplied separately. Passing the full submission ZIP instead of ESM_2.zip also checks the manuscript table. The verification script reads the stored numerical results in the supplement. Compare newly computed CSVs with Verification/ in the supplement. Use a separate directory to preserve reference outputs. Exact file checks are environment-sensitive, particularly fonts and plotting library versions. A mismatch warrants investigation.

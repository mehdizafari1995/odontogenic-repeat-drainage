# Further surgery after drainage of odontogenic infections

Reproducible analyses of published aggregate cohorts. These files accompany a systematic review in preparation. Clinical adjudication of selected decisions remains open.

## Reproduce the review

1. Open [the notebook](https://colab.research.google.com/github/mehdizafari1995/odontogenic-repeat-drainage/blob/main/Repeat_drainage_from_Excel.ipynb) in Google Colab and choose **Run all**.
2. At the prompt upload `Repeat_drainage_inputs.xlsx` from this repository. The workbook is a frozen extraction snapshot. The notebook applies subsequent screening amendments including the supplementary search, without overwriting the input.
3. Download the generated ZIP containing eight figures, numerical outputs, the screening update and checksums. Locally the notebook reads the workbook from the working directory. The tested Python version is 3.12.14. Package versions are in `requirements.txt`.
4. Run `python overlap_audit.py path/to/output.zip` to check membership and paired contrasts, and `python numerical_check.py` in the workbook directory to check 33 estimates and the two-stage model with separate numerical methods.

The main estimate describes further infection-related surgery, including probable events. Only one cohort documented the strict outcome of unplanned repeat drainage before discharge. The exploratory Aditya calculation uses abstract counts under unconfirmed assumptions and never enters the main analysis. The profile-likelihood routine bounds Newton steps when estimating conditional modes. Its corrected conditional interval is 3.89–12.25%. Computational checks cannot confirm individual source classifications or rule out sharing of patients.

Input SHA-256: `92bd71d9e050220bda8e543699f86b1ed6596c81e4fc8971ca6140ba05e2b50d`

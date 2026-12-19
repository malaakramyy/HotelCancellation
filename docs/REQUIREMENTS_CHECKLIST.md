# Requirements checklist: where each item is covered
Egyptian Chinese University · Computer Science and Information Systems

| Requirement | Where |
|---|---|
| **01** Problem, users, objective, success criteria, dataset source / license / limits | Notebook 1.1, 1.2 |
| 01 Load data, random records, shape, types, unique counts, statistics, target balance | 1.3 to 1.7 |
| 01 Task type, target, features, IDs / personal data / leakage | 1.6, 1.8 |
| **02** Missing values, duplicates, invalid values, outliers (IQR, Z-score, boxplots), before/after | 2.1 to 2.5 |
| **03** Univariate, bivariate, multivariate (VIF, invalid combinations, rare categories), 4 findings | 3.A to 3.D |
| **04** X / y, stratified split, imputation + encoding + scaling inside the pipeline (train only), new features with and without, class imbalance | 4.1 to 4.6 |
| **05** 3 different algorithms, default baselines, 5-fold CV, tuning on training data, default vs tuned, runtime and complexity | 5.1 to 5.4 |
| **06** Accuracy, precision, recall, F1, ROC-AUC, confusion matrix, threshold trade-off, risk bands, error analysis, calibration, time-based check, bias check, test set used once | 6.1 to 6.4, 7.4 |
| **07** SHAP global + local, permutation importance, comparison between methods, plain-language reading, domain check, bias and limits | 7.1 to 7.4 |
| **08** Saved full pipeline, reload check, same feature schema as the app, input validation, friendly errors, unknown categories | 8.1 to 8.3b, `app/app.py`, `tests/test_app.py` |
| 08 Prediction + XAI in the app, score labelled "probability" only after the calibration check | `app/app.py` |
| 08 Deployment link or launch guide | `README.md` (live app + local launch) |
| 08 Screenshots of the working app and the passing test | `docs/screenshots/`, report Section 11 |
| Submission: source code, dataset provenance, dependency file | all folders of the project, `requirements*.txt`, notebook 1.2 |
| Submission: written workflow | `docs/HotelCancellation_Report.docx` and `.pdf` (report) and `docs/Hotel_Cancellation_Project.html` (notebook with outputs) |
| Submission: saved model, working app, short demo | `models/model.joblib`, `app/app.py`, `docs/DEMO_SCRIPT.md`, demo video: https://drive.google.com/file/d/1o1uRW9sdipDu_Srnc5Xnb0Ogs4RCHKJj/view?usp=sharing |
| Presentation | `docs/HotelCancellation_Presentation.pptx` |

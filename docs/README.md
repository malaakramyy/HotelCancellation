# Hotel Cancellation Risk Manager

Predicts the risk that a hotel booking will be canceled, explains why, and suggests an action.
Machine Learning final project, idea 36 (dataset: *Hotel Booking Demand*, Antonio, Almeida & Nunes, Data in Brief 2019, CC BY 4.0; also on Kaggle).

| | |
|---|---|
| Source code | https://github.com/malaakramyy/HotelCancellation |
| Live app | https://hotelcancellation.streamlit.app/ |
| Demo video | *(add your link here: Drive / YouTube Unlisted; recording script in `DEMO_SCRIPT.md`)* |

## Files
| File | What it is |
|---|---|
| `Hotel_Cancellation_Project.ipynb` | The whole workflow, in the order of the requirements: 01 Problem & data, 02 Cleaning, 03 EDA, 04 Preprocessing, 05 Models, 06 Evaluation, 07 XAI (SHAP), 08 App |
| `Hotel_Cancellation_Project.html` | The same notebook with all outputs, readable without Python (this is the written report) |
| `common.py` | Feature schema and explanation function shared by the notebook and the app |
| `app.py` | Streamlit app (prediction, local explanation, what-if lab, model insights) |
| `test_app.py` | Automatic test of the app (valid input, invalid input, unknown values) |
| `model.joblib` | Saved pipeline (preprocessing + model) with the info the app needs |
| `hotel_bookings.csv` | Dataset (see provenance above) |
| `outputs/` | Figures made by the notebook |
| `requirements.txt` / `requirements-notebook.txt` | Dependencies for the app / for re-running the notebook |
| `DEMO_SCRIPT.md` | 2-minute demo script and checklist |

## How to run locally
1. `pip install -r requirements.txt` (Python 3.10 to 3.13; scikit-learn is pinned because `model.joblib` was saved with it)
2. `streamlit run app.py` and open the link shown in the terminal.
3. *(Optional)* `python test_app.py` runs the automatic app tests.
4. *(Optional)* to re-run the notebook: `pip install -r requirements-notebook.txt`, open the notebook and run all cells (about 15 minutes). This recreates `model.joblib` and `outputs/`.

**Deploying on Streamlit Community Cloud:** push every file in this folder to GitHub (especially `model.joblib`, `common.py`, `requirements.txt`), create the app with `app.py` as the main file, and under *Advanced settings* choose Python 3.11 or 3.12.

## Main results (untouched test set, used once)
ROC-AUC 0.892 | F1 0.671 | Precision 0.722 | Recall 0.626 | Accuracy 0.829 (Hist Gradient Boosting, tuned, selected by 5-fold CV ROC-AUC).
Success criteria from the notebook (ROC-AUC >= 0.85, F1 >= 0.65) are met.
On a time-based check (train on 2015-2016, test on 2017) ROC-AUC drops to 0.803, so the numbers can be optimistic for future bookings.
It is a decision-support prototype: never use it to refuse a guest. See the limitations in section 7.4 of the notebook.

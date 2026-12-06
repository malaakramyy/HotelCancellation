# Hotel Cancellation Risk Manager

Predicts the risk that a hotel booking will be canceled, explains why, and suggests an action.
Machine Learning project, idea 36 (dataset: *Hotel Booking Demand*, Antonio, Almeida & Nunes, Data in Brief 2019, CC BY 4.0).

## Files
| File | What it is |
|---|---|
| `Hotel_Cancellation_Project.ipynb` | The whole workflow, in the order of the requirements: 01 Problem & data, 02 Cleaning, 03 EDA, 04 Preprocessing, 05 Models, 06 Evaluation, 07 XAI, 08 App |
| `common.py` | Feature schema and explanation function shared by the notebook and the app |
| `app.py` | Streamlit app |
| `model.joblib` | Saved pipeline (preprocessing + model) with the info the app needs |
| `hotel_bookings.csv` | Dataset |
| `outputs/` | Figures made by the notebook |

## How to run
1. `pip install -r requirements.txt` (Python 3.9 or newer; versions are pinned on purpose)
2. *(Optional)* open the notebook and run all cells. This recreates `model.joblib` and `outputs/`.
3. `streamlit run app.py` and open the link shown in the terminal.

## Main results (untouched test set)
ROC-AUC 0.892 | F1 0.669 | Precision 0.732 | Recall 0.616 (Hist Gradient Boosting, tuned).
It is a decision-support prototype: never use it to refuse a guest. See the limitations in section 7.4 of the notebook.

# Hotel Cancellation Risk Manager

Predicts the risk that a hotel booking will be canceled, explains why, and suggests an action.
**Egyptian Chinese University** · Department of **Computer Science and Information Systems**
Machine Learning final project, idea 36 (dataset: *Hotel Booking Demand*, Antonio, Almeida & Nunes, Data in Brief 2019, CC BY 4.0; also on Kaggle).

| | |
|---|---|
| Source code | https://github.com/malaakramyy/HotelCancellation |
| Live app | https://hotelcancellation.streamlit.app/ |
| Demo video | https://drive.google.com/file/d/1o1uRW9sdipDu_Srnc5Xnb0Ogs4RCHKJj/view?usp=sharing (recording script in `docs/DEMO_SCRIPT.md`) |
| Presentation | `docs/HotelCancellation_Presentation.pptx` |

## Project structure
```
HotelCancellation/
├── README.md                  <- you are here
├── requirements.txt           <- packages needed to run the app
├── requirements-notebook.txt  <- packages needed to re-run the notebook (includes the app ones)
├── data/
│   └── hotel_bookings.csv     <- the dataset
├── notebooks/
│   └── Hotel_Cancellation_Project.ipynb   <- the whole workflow (sections 01 to 09)
├── app/
│   ├── app.py                 <- Streamlit app
│   └── common.py              <- feature schema shared by the notebook and the app
├── models/
│   └── model.joblib           <- saved pipeline (preprocessing + model + app info)
├── outputs/
│   └── figures/               <- 14 figures made by the notebook
├── tests/
│   └── test_app.py            <- automatic test of the app
└── docs/
    ├── HotelCancellation_Report.docx          <- the project report (Word)
    ├── HotelCancellation_Report.pdf           <- the project report (PDF)
    ├── Hotel_Cancellation_Project.html        <- the notebook with all outputs
    ├── HotelCancellation_Presentation.pptx    <- the presentation
    ├── REQUIREMENTS_CHECKLIST.md              <- where each project requirement is covered
    ├── DEMO_SCRIPT.md                         <- 2-minute demo script
    ├── app_demo_screenshot.png                <- screenshot of the app (live version)
    └── screenshots/                           <- 5 screenshots: what-if example, What-if Lab, Model Insights, input validation, passing tests
```

## How to run locally
All commands are run from the **project root folder** (the one that contains this README).
1. `pip install -r requirements.txt` (Python 3.10 to 3.13; scikit-learn is pinned because `models/model.joblib` was saved with it)
2. `streamlit run app/app.py` and open the link shown in the terminal.
3. *(Optional)* `python tests/test_app.py` runs the automatic app tests.
4. *(Optional)* to re-run the notebook: `pip install -r requirements-notebook.txt`, then `jupyter notebook notebooks/Hotel_Cancellation_Project.ipynb` and run all cells (about 15 minutes). This recreates `models/model.joblib` and `outputs/figures/`.

**Deploying on Streamlit Community Cloud:** push the whole folder to GitHub, create the app and set the main file path to `app/app.py`, and under *Advanced settings* choose Python 3.11 or 3.12. `requirements.txt` stays in the root folder.

## Main results (untouched test set, used once)
ROC-AUC 0.892 | F1 0.671 | Precision 0.722 | Recall 0.626 | Accuracy 0.829 (Hist Gradient Boosting, tuned, selected by 5-fold CV ROC-AUC).
Success criteria from the notebook (ROC-AUC >= 0.85, F1 >= 0.65) are met.
On a time-based check (train on 2015-2016, test on 2017) ROC-AUC drops to 0.803, so the numbers can be optimistic for future bookings.
It is a decision-support prototype: never use it to refuse a guest. See the limitations in section 7.4 of the notebook.

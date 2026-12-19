# app/app.py - Streamlit app "Hotel Cancellation Radar"
# Run from the project root folder:   streamlit run app/app.py
#
# What this file does (top to bottom):
#   1. loads the saved model        2. draws the booking form (sidebar)
#   3. validates the input          4. predicts + explains (3 tabs)
from pathlib import Path                                     # builds file paths that work on any computer
import joblib, numpy as np, pandas as pd, streamlit as st
import matplotlib.pyplot as plt
from common import add_features, local_explain               # common.py sits in this same folder (app/)

# Project root = the folder that contains app/, models/, data/ ... (works no matter where you start the app from)
ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "model.joblib"                # the saved pipeline created by the notebook (section 8.1)

# ---------------- Page setup and styling ----------------
st.set_page_config(page_title="Hotel Cancellation Radar", page_icon="🏨", layout="wide")
st.markdown("""<style>
.hero{padding:26px 32px;border-radius:18px;background:linear-gradient(120deg,#2d1b69,#6c5ce7 60%,#00b894);color:white;margin-bottom:18px}
.hero h1{margin:0;font-size:2.2rem}.hero p{margin:4px 0 0;opacity:.9}
.card{padding:16px;border-radius:14px;background:#1e1e2f;color:white;text-align:center;border:1px solid #3a3a5a}
.card h2{margin:0;font-size:2rem}.card span{opacity:.7;font-size:.85rem}
</style>""", unsafe_allow_html=True)
# Title banner at the top of the page
st.markdown('<div class="hero"><h1>🏨 Hotel Cancellation Radar</h1><p>Enter a booking → get its cancellation risk, '
            'the reasons behind it, and what to do about it.</p></div>', unsafe_allow_html=True)

@st.cache_resource                                            # load the saved pipeline ONCE (not on every click)
def load(): return joblib.load(MODEL_PATH)
try:
    B = load()
except Exception as e:                                        # e.g. missing file or a different scikit-learn version
    st.error("⚠️ The saved model could not be loaded. Check that models/model.joblib exists and that the "
             "packages in requirements.txt are installed.\n\n" + str(e)); st.stop()
# B is a dictionary saved by the notebook: model = fitted pipeline, cols = feature names the model expects,
# cats = allowed values of each category (used to fill the dropdowns), plus metrics and importance tables
model, cols, cats = B["model"], B["cols"], B["cats"]

# ---------------- Sidebar: booking form ----------------
sb = st.sidebar; sb.header("📝 Booking details")
d = {}
d["hotel"] = sb.selectbox("Hotel", cats["hotel"])
d["arrival_date_month"] = sb.selectbox("Arrival month", cats["arrival_date_month"], index=6)
d["lead_time"] = sb.slider("Lead time (days between booking and arrival)", 0, 700, 90)
d["stays_in_weekend_nights"] = sb.number_input("Weekend nights", 0, 20, 1)
d["stays_in_week_nights"] = sb.number_input("Week nights", 0, 50, 2)
d["adults"] = sb.number_input("Adults", 0, 10, 2)
d["children"] = sb.number_input("Children", 0, 9, 0)
d["babies"] = sb.number_input("Babies", 0, 4, 0)
d["adr"] = sb.number_input("Average daily rate (€)", 0.0, 1000.0, 100.0, step=5.0)
d["meal"] = sb.selectbox("Meal plan", cats["meal"])
d["country"] = sb.selectbox("Guest country", ["PRT", "GBR", "FRA", "ESP", "DEU", "ITA", "IRL", "BEL", "BRA", "NLD", "Other"])
d["market_segment"] = sb.selectbox("Market segment", cats["market_segment"], index=cats["market_segment"].index("Online TA"))
d["distribution_channel"] = sb.selectbox("Distribution channel", cats["distribution_channel"])
d["deposit_type"] = sb.selectbox("Deposit type", cats["deposit_type"])
d["customer_type"] = sb.selectbox("Customer type", cats["customer_type"], index=cats["customer_type"].index("Transient"))
d["reserved_room_type"] = sb.selectbox("Reserved room type", cats["reserved_room_type"])
d["is_repeated_guest"] = int(sb.checkbox("Repeated guest"))
d["previous_cancellations"] = sb.number_input("Previous cancellations", 0, 30, 0)
d["previous_bookings_not_canceled"] = sb.number_input("Previous bookings not canceled", 0, 80, 0)
d["days_in_waiting_list"] = sb.number_input("Days on waiting list", 0, 400, 0)
d["required_car_parking_spaces"] = sb.number_input("Parking spaces", 0, 8, 0)
d["total_of_special_requests"] = sb.slider("Special requests", 0, 5, 0)

# ---------------- Input validation (friendly errors instead of crashes) ----------------
errors = []
if any(v is None for v in d.values()): errors.append("Some fields are empty.")              # missing entries
if d["adults"] + d["children"] + d["babies"] < 1: errors.append("At least one guest is required.")
if d["stays_in_weekend_nights"] + d["stays_in_week_nights"] < 1: errors.append("The stay must be at least 1 night.")
if d["adr"] <= 0: errors.append("Daily rate must be greater than 0.")
for c in cats:                                                                              # unknown categories
    if c in d and d[c] not in cats[c]: errors.append(f"Unknown value for {c}: {d[c]}")
if d["adr"] > B["adr_cap"]: st.sidebar.warning(f"Rates above €{B['adr_cap']:.0f} are treated as €{B['adr_cap']:.0f} by the model (same cap as in training).")
if errors:
    for e in errors: st.error("⚠️ " + e)
    st.stop()                                                                               # stop before predicting

# ---------------- Build the row with the SAME schema as training ----------------
d_model = {**d, "adr": min(d["adr"], B["adr_cap"])}                        # same price cap as in training
row = add_features(pd.DataFrame([d_model]))[cols]
p = model.predict_proba(row)[0, 1]                           # cancellation risk score
nights = d["stays_in_weekend_nights"] + d["stays_in_week_nights"]
at_risk = p * d["adr"] * nights                              # expected revenue we may lose
level, color, action = (("LOW", "#00b894", "Confirm normally. No special action needed.") if p < .3 else
                        ("MEDIUM", "#fdcb6e", "Send a reminder email and offer free date changes.") if p < .6 else
                        ("HIGH", "#d63031", "Ask for a deposit, call the guest, or consider controlled overbooking."))

# ---------------- Results: risk level, suggested action and three tabs ----------------
tab1, tab2, tab3 = st.tabs(["🎯 Prediction & Why", "🔮 What-if Lab", "📊 Model Insights"])

# ---------------- Tab 1: the prediction and the reasons behind it ----------------
with tab1:
    label = "Cancellation probability" if B["well_calibrated"] else "Cancellation risk score"   # calibrated or not
    c1, c2, c3 = st.columns(3)
    c1.markdown(f'<div class="card"><span>{label}</span><h2 style="color:{color}">{p:.0%}</h2></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="card"><span>Risk level</span><h2 style="color:{color}">{level}</h2></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="card"><span>Expected revenue at risk</span><h2>€{at_risk:,.0f}</h2></div>', unsafe_allow_html=True)
    st.progress(float(p)); st.info("💡 Suggested action: " + action)
    # Local explanation: which features pushed THIS booking's risk up (red) or down (green)
    ex = local_explain(model, row, B["baseline"]).head(8)[::-1]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.barh([f"{f} = {row.iloc[0][f]}" for f in ex.index], ex.values * 100, color=["#d63031" if v > 0 else "#00b894" for v in ex])
    ax.set_xlabel("Change in risk vs a typical booking (percentage points)"); ax.set_title("Why this score? red = raises risk, green = lowers risk")
    st.pyplot(fig)
    top = ex.index[-1]; up = "raises" if ex.iloc[-1] > 0 else "lowers"
    p_typ = model.predict_proba(pd.DataFrame([B["baseline"]])[cols])[0, 1]                      # reference booking risk
    st.caption(f"A typical booking has {p_typ:.0%} risk. Biggest factor here: **{top}** ({row.iloc[0][top]}) {up} it by "
               f"{abs(ex.iloc[-1]) * 100:.0f} points on its own. Effects are measured one feature at a time and can "
               "interact, so they do not add up exactly; they show model behaviour, not proven causes.")

# ---------------- Tab 2: what-if lab (change one input, see how the risk moves) ----------------
with tab2:
    st.subheader("What happens if the booking changes?")
    a, b = st.columns(2)
    sweep = pd.concat([row] * 40, ignore_index=True); sweep["lead_time"] = np.linspace(0, 700, 40)   # lead-time sweep
    a.line_chart(pd.Series(model.predict_proba(sweep)[:, 1], index=sweep["lead_time"].astype(int), name="risk"))
    a.caption("Risk vs lead time (other inputs fixed)")
    dep = pd.concat([row] * len(cats["deposit_type"]), ignore_index=True); dep["deposit_type"] = cats["deposit_type"]
    b.bar_chart(pd.Series(model.predict_proba(dep)[:, 1], index=cats["deposit_type"], name="risk"))
    b.caption("Risk under each deposit policy (dataset quirk: 'Non Refund' bookings mostly cancelled)")

# ---------------- Tab 3: model quality and global explanations ----------------
with tab3:
    st.subheader(f"Selected model: {B['name']}")
    cols_m = st.columns(5)
    for c, (k, v) in zip(cols_m, B["metrics"].items()): c.metric(k, f"{v:.3f}")                  # held-out test metrics
    st.dataframe(B["results"].round(3))                                # default vs tuned comparison
    g1, g2 = st.columns(2)                                                                       # global importance
    g1.caption("Permutation importance (ROC-AUC drop when the field is shuffled)")
    g1.bar_chart(B["importance"].head(12)[::-1])
    if "shap_importance" in B:
        g2.caption("SHAP importance (average effect of the field on the risk score)")
        g2.bar_chart(B["shap_importance"].head(12)[::-1])
    st.warning("Decision-support prototype trained on 2 Portuguese hotels (2015-2017). Do not use it to refuse guests, "
               "and re-check it on your own data before real use.")

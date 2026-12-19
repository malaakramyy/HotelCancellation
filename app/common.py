# app/common.py - shared by the notebook (notebooks/) and the Streamlit app (app/app.py)
# so both use the EXACT same feature schema. It holds: the column lists, add_features() and local_explain().
import pandas as pd

TARGET = "is_canceled"

# Top-10 countries are kept; every other country becomes "Other" (avoids 170+ rare categories)
TOP_COUNTRIES = ["PRT", "GBR", "FRA", "ESP", "DEU", "ITA", "IRL", "BEL", "BRA", "NLD"]

# Features known AT BOOKING TIME (no leakage columns such as reservation_status)
CAT = ["hotel", "arrival_date_month", "meal", "country_grp", "market_segment",
       "distribution_channel", "deposit_type", "customer_type", "reserved_room_type"]
BASE_NUM = ["lead_time", "stays_in_weekend_nights", "stays_in_week_nights", "adults", "children",
            "babies", "is_repeated_guest", "previous_cancellations", "previous_bookings_not_canceled",
            "days_in_waiting_list", "adr", "required_car_parking_spaces", "total_of_special_requests"]
NEW_NUM = ["total_nights", "total_guests", "has_kids", "total_cost"]  # engineered features
FEATURES = BASE_NUM + NEW_NUM + CAT


def add_features(df):
    """Create the engineered features from raw booking columns."""
    df = df.copy()
    df["country_grp"] = df["country"].where(df["country"].isin(TOP_COUNTRIES), "Other")  # group rare countries
    df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]      # whole stay length
    df["total_guests"] = df["adults"] + df["children"] + df["babies"]                    # party size
    df["has_kids"] = ((df["children"] + df["babies"]) > 0).astype(int)                   # 1 if kids travel
    df["total_cost"] = df["adr"] * df["total_nights"]                                    # money at stake
    return df


def local_explain(model, row, baseline):
    """Explain ONE booking: start from a 'typical' booking, change ONE feature to this booking's value,
    and see how the risk moves. Positive = pushes cancellation risk UP, negative = pushes it DOWN."""
    typical = pd.DataFrame([baseline])[row.columns]         # the typical booking (median / most common values)
    p_typical = model.predict_proba(typical)[0, 1]          # its risk = our reference point
    out = {}
    for f in row.columns:                                   # only the features the model was trained on
        tmp = typical.copy()
        tmp[f] = row[f].values                              # change just this one feature
        out[f] = model.predict_proba(tmp)[0, 1] - p_typical # risk change caused by this feature alone
    return pd.Series(out).sort_values(key=abs, ascending=False)

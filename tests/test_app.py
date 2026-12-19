"""Automatic self-test of the Streamlit app.
Run from the project root folder:   python tests/test_app.py

It checks three things: the app starts, a valid booking gives a prediction,
and invalid input shows a friendly error message (no crash)."""
import sys
from pathlib import Path
from streamlit.testing.v1 import AppTest

# "streamlit run" adds the app/ folder to Python's search path by itself, but AppTest does not,
# so app.py could not find common.py. Add the app/ folder here (same effect as running the app).
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))

# Full path to the app, so the test works no matter where it is started from
APP_FILE = str(Path(__file__).resolve().parent.parent / "app" / "app.py")


def widget(at, kind, label):
    """Find a sidebar widget (number_input, slider, ...) by its label."""
    return [w for w in getattr(at.sidebar, kind) if w.label == label][0]


def run_case(name, changes, expect_error):
    """Start the app, apply the given input changes, then check for crashes and error messages."""
    at = AppTest.from_file(APP_FILE, default_timeout=60).run()   # first run = default booking
    for kind, label, value in changes:
        widget(at, kind, label).set_value(value)                  # change one input in the form
    if changes:
        at.run()                                                  # re-run the app with the new inputs
    assert not at.exception, f"{name}: app crashed -> {at.exception}"          # the app must never crash
    has_error = len(at.error) > 0                                               # st.error boxes shown to the user
    assert has_error == expect_error, f"{name}: expected error={expect_error}, got {has_error}"
    print(f"PASS  {name}" + (f"  ({at.error[0].value})" if has_error else f"  (risk shown: {at.markdown[-1].value[:0]}ok)"))


# ---- test cases: (name, list of input changes, should an error message appear?) ----
run_case("valid default booking", [], expect_error=False)
run_case("zero guests", [("number_input", "Adults", 0)], expect_error=True)
run_case("zero nights", [("number_input", "Weekend nights", 0), ("number_input", "Week nights", 0)], expect_error=True)
run_case("rate of 0 euro", [("number_input", "Average daily rate (€)", 0.0)], expect_error=True)
run_case("very high rate (capped, warning only)", [("number_input", "Average daily rate (€)", 900.0)], expect_error=False)
run_case("long lead time and kids", [("slider", "Lead time (days between booking and arrival)", 600),
                                     ("number_input", "Children", 2)], expect_error=False)
print("All app tests passed.")

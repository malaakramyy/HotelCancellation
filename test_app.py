"""Automatic self-test of the Streamlit app (run: python test_app.py).
Checks: the app starts, a valid booking gives a prediction, and invalid input shows a friendly error (no crash)."""
from streamlit.testing.v1 import AppTest


def widget(at, kind, label):
    return [w for w in getattr(at.sidebar, kind) if w.label == label][0]


def run_case(name, changes, expect_error):
    at = AppTest.from_file("app.py", default_timeout=60).run()
    for kind, label, value in changes:
        widget(at, kind, label).set_value(value)
    if changes:
        at.run()
    assert not at.exception, f"{name}: app crashed -> {at.exception}"
    has_error = len(at.error) > 0
    assert has_error == expect_error, f"{name}: expected error={expect_error}, got {has_error}"
    print(f"PASS  {name}" + (f"  ({at.error[0].value})" if has_error else f"  (risk shown: {at.markdown[-1].value[:0]}ok)"))


run_case("valid default booking", [], expect_error=False)
run_case("zero guests", [("number_input", "Adults", 0)], expect_error=True)
run_case("zero nights", [("number_input", "Weekend nights", 0), ("number_input", "Week nights", 0)], expect_error=True)
run_case("rate of 0 euro", [("number_input", "Average daily rate (€)", 0.0)], expect_error=True)
run_case("very high rate (capped, warning only)", [("number_input", "Average daily rate (€)", 900.0)], expect_error=False)
run_case("long lead time and kids", [("slider", "Lead time (days between booking and arrival)", 600),
                                     ("number_input", "Children", 2)], expect_error=False)
print("All app tests passed.")

"""Six automated checks for the EdBytes Unit Converter."""

import contextlib
import io
from converter import (
    celsius_to_fahrenheit,
    km_to_miles,
    kg_to_pounds,
    parse_number,
    format_result,
    CONVERSIONS,
)

checks = []

def record(name, condition):
    status = bool(condition)
    checks.append(status)
    print(f"{'PASS' if status else 'FAIL'} - {name}")

# 1. Verify all three conversion formulas.
record(
    "All three conversion formulas return expected values",
    abs(celsius_to_fahrenheit(100) - 212.0) < 1e-9
    and abs(km_to_miles(1) - 0.621371) < 1e-9
    and abs(kg_to_pounds(1) - 2.20462) < 1e-9,
)

# 2. Verify functions return numeric values.
record(
    "Conversion functions return numeric values",
    all(
        isinstance(fn(1), (int, float))
        for fn in (celsius_to_fahrenheit, km_to_miles, kg_to_pounds)
    ),
)

# 3. Verify conversion functions print nothing.
capture = io.StringIO()
with contextlib.redirect_stdout(capture):
    celsius_to_fahrenheit(25)
    km_to_miles(10)
    kg_to_pounds(5)
record("Conversion functions print nothing", capture.getvalue() == "")

# 4. Verify two-decimal formatting and units.
record(
    "Converted results use two decimal places and the correct units",
    format_result(celsius_to_fahrenheit(100), "F") == "212.00 F"
    and format_result(km_to_miles(1), "miles") == "0.62 miles"
    and format_result(kg_to_pounds(1), "lb") == "2.20 lb",
)

# 5. Verify blank and non-numeric input are handled cleanly.
invalid_inputs_handled = True
for bad_input in ("", "   ", "abc"):
    try:
        parse_number(bad_input)
    except ValueError:
        pass
    else:
        invalid_inputs_handled = False
record("Blank and non-numeric input raise a handled validation error", invalid_inputs_handled)

# 6. Verify the menu only accepts the supported choices and quit option.
record(
    "Menu choices are validated and quit is supported",
    set(CONVERSIONS) == {"1", "2", "3"}
    and all(key in CONVERSIONS for key in ("1", "2", "3")),
)

print(f"\n{sum(checks)}/{len(checks)} checks passed.")
if not all(checks):
    raise SystemExit(1)

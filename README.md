# EdBytes Unit Converter

A menu-driven Python unit converter built with reusable functions and the Python standard library.

## Features

- Celsius to Fahrenheit
- Kilometers to miles
- Kilograms to pounds
- Results displayed to two decimal places
- Clear handling for blank input, non-numeric input, and invalid menu choices
- Automated six-check test script

## Requirements

- Python 3.10 or newer
- No third-party packages

## Run the application

Open a terminal in this folder and run:

```bash
python converter.py
```

Choose `1`, `2`, or `3`, enter a numeric value, and read the converted result. Enter `Q` to quit.

## Run the checks

```bash
python check_converter.py
```

The test script verifies the conversion formulas, numeric return values, absence of printed output from conversion functions, two-decimal formatting, input validation, and supported menu choices.

## Conversion formulas

| Conversion | Formula |
|---|---|
| Celsius to Fahrenheit | `(celsius * 9 / 5) + 32` |
| Kilometers to miles | `kilometers * 0.621371` |
| Kilograms to pounds | `kilograms * 2.20462` |

## Design notes

The conversion functions contain only calculation logic and return numeric values. Input parsing, menu interaction, error messages, and result formatting are handled separately. This makes the conversion logic reusable and easier to test.

## Example

```text
=== EDBytes Unit Converter ===
1. Celsius to Fahrenheit
2. Kilometers to Miles
3. Kilograms to Pounds
Q. Quit

Select an option (1-3 or Q): 1
Enter value in Celsius: 100
Converted value: 212.00 F
```

## Learning reflection

I practised breaking a program into small reusable functions, returning values instead of printing from calculation functions, validating user input, and testing expected results. I learned that separating calculations from the menu makes a program easier to maintain and verify.

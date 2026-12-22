"""EdBytes Unit Converter.

A small, menu-driven converter demonstrating reusable functions,
input validation, and clean separation between logic and presentation.
"""

from typing import Callable

def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def km_to_miles(kilometers: float) -> float:
    """Convert kilometers to miles."""
    return kilometers * 0.621371


def kg_to_pounds(kilograms: float) -> float:
    """Convert kilograms to pounds."""
    return kilograms * 2.20462


CONVERSIONS: dict[str, tuple[str, str, Callable[[float], float]]] = {
    "1": ("Celsius", "F", celsius_to_fahrenheit),
    "2": ("Kilometers", "miles", km_to_miles),
    "3": ("Kilograms", "lb", kg_to_pounds),
}


def parse_number(raw_value: str) -> float:
    """Parse a non-empty numeric string or raise ValueError."""
    cleaned = raw_value.strip()
    if not cleaned:
        raise ValueError("Input cannot be blank. Please enter a number.")
    try:
        return float(cleaned)
    except ValueError as exc:
        raise ValueError("Invalid number. Please enter a numeric value, such as 25 or 3.5.") from exc


def format_result(value: float, unit: str) -> str:
    """Format a converted value to two decimal places and append its unit."""
    return f"{value:.2f} {unit}"


def run_converter() -> None:
    """Display the menu and process conversions until the user exits."""
    print("\n=== EDBytes Unit Converter ===")
    print("1. Celsius to Fahrenheit")
    print("2. Kilometers to Miles")
    print("3. Kilograms to Pounds")
    print("Q. Quit")

    while True:
        choice = input("\nSelect an option (1-3 or Q): ").strip().lower()

        if choice in {"q", "quit"}:
            print("Thank you for using the Unit Converter.")
            break

        conversion = CONVERSIONS.get(choice)
        if conversion is None:
            print("Invalid menu choice. Please select 1, 2, 3, or Q.")
            continue

        source_unit, target_unit, conversion_function = conversion
        raw_value = input(f"Enter value in {source_unit}: ")

        try:
            value = parse_number(raw_value)
        except ValueError as error:
            print(f"Input error: {error}")
            continue

        converted_value = conversion_function(value)
        print(f"Converted value: {format_result(converted_value, target_unit)}")


if __name__ == "__main__":
    run_converter()

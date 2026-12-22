"""Temperature conversion between Celsius, Fahrenheit and Kelvin."""

UNITS = {"Celsius": "°C", "Fahrenheit": "°F", "Kelvin": "K"}

ABSOLUTE_ZERO_C = -273.15


def to_celsius(value: float, unit: str) -> float:
    if unit == "Celsius":
        return value
    if unit == "Fahrenheit":
        return (value - 32) * 5 / 9
    if unit == "Kelvin":
        return value + ABSOLUTE_ZERO_C
    raise ValueError(f"Unknown unit: {unit}")


def from_celsius(celsius: float, unit: str) -> float:
    if unit == "Celsius":
        return celsius
    if unit == "Fahrenheit":
        return celsius * 9 / 5 + 32
    if unit == "Kelvin":
        return celsius - ABSOLUTE_ZERO_C
    raise ValueError(f"Unknown unit: {unit}")


def convert(value: float, source: str, target: str) -> float:
    """Convert a temperature, rejecting values below absolute zero."""
    celsius = to_celsius(value, source)
    if celsius < ABSOLUTE_ZERO_C - 1e-9:
        raise ValueError("Temperature is below absolute zero (-273.15 °C).")
    return from_celsius(celsius, target)

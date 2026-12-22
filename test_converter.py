import pytest

from converter import UNITS, convert


@pytest.mark.parametrize(
    "value, source, target, expected",
    [
        (0, "Celsius", "Fahrenheit", 32),
        (100, "Celsius", "Fahrenheit", 212),
        (-40, "Fahrenheit", "Celsius", -40),
        (0, "Kelvin", "Celsius", -273.15),
        (32, "Fahrenheit", "Kelvin", 273.15),
    ],
)
def test_known_values(value, source, target, expected):
    assert convert(value, source, target) == pytest.approx(expected)


def test_round_trip():
    for source in UNITS:
        for target in UNITS:
            assert convert(convert(300, source, target), target, source) == pytest.approx(300)


def test_below_absolute_zero_is_rejected():
    with pytest.raises(ValueError):
        convert(-1, "Kelvin", "Celsius")

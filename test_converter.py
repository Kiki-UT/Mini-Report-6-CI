import pytest

from converter import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    km_to_miles,
    miles_to_km,
)


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32


def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0


def test_km_to_miles():
    assert km_to_miles(1) == pytest.approx(0.621371)


def test_miles_to_km():
    assert miles_to_km(1) == pytest.approx(1 / 0.621371)


def test_negative_km():
    with pytest.raises(ValueError):
        km_to_miles(-1)


def test_negative_miles():
    with pytest.raises(ValueError):
        miles_to_km(-1)
        

# Unit tests for discount calculator

import pytest
from app.discount import calculate_discount


def test_calculate_discount():
    assert calculate_discount(1000, 10) == 900.0


def test_zero_discount():
    assert calculate_discount(1000, 0) == 1000.0


def test_full_discount():
    assert calculate_discount(1000, 100) == 0.0


def test_negative_price():
    with pytest.raises(ValueError):
        calculate_discount(-100, 10)


def test_discount_greater_than_100():
    with pytest.raises(ValueError):
        calculate_discount(1000, 120)

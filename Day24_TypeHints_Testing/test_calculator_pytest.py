"""
Tests for calculator.py written in pytest style.

pytest is NOT part of the standard library. Install it once with:
    pip install pytest
(best inside a virtual environment, see Day 15)

Run (from this folder):
    python -m pytest                      # runs ALL test_*.py files (unittest ones too!)
    python -m pytest -v test_calculator_pytest.py
    python -m pytest -k divide            # only tests with "divide" in the name

If pytest is not installed, this file cannot run - that's OK, the
unittest version (test_calculator_unittest.py) tests the same things.
"""

import pytest

from calculator import Calculator, add, average, divide, is_even, parse_expression


# ---- Plain functions + plain assert: that's all pytest needs ----
def test_add():
    assert add(2, 3) == 5


def test_add_floats():
    assert add(0.1, 0.2) == pytest.approx(0.3)   # safe float comparison


def test_is_even():
    assert is_even(4)
    assert not is_even(7)


def test_average():
    assert average([1, 2, 3, 4]) == 2.5


# ---- Checking exceptions ----
def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError, match="divide by zero"):
        divide(1, 0)


def test_average_empty():
    with pytest.raises(ValueError):
        average([])


# ---- parametrize: one test function, many cases ----
@pytest.mark.parametrize(
    "text, expected",
    [
        ("3 + 4", 7),
        ("10 - 15", -5),
        ("2 * 8", 16),
        ("9 / 3", 3),
        ("2.5 * 2", 5),
    ],
)
def test_parse_valid(text, expected):
    assert parse_expression(text) == expected


@pytest.mark.parametrize("bad", ["3 +", "a + 1", "3 ^ 4", "", "1 + 2 + 3"])
def test_parse_invalid(bad):
    with pytest.raises(ValueError):
        parse_expression(bad)


# ---- Fixtures: reusable setup, injected by parameter name ----
@pytest.fixture
def calc():
    """A fresh Calculator for every test that asks for 'calc'."""
    c = Calculator()
    yield c              # the test runs here
    c.clear()            # teardown code after yield


@pytest.fixture
def calc_with_history(calc):  # fixtures can use other fixtures
    calc.calculate("1 + 1")
    calc.calculate("2 * 3")
    return calc


def test_starts_empty(calc):
    assert calc.history == []
    assert calc.last() is None


def test_history(calc_with_history):
    assert len(calc_with_history.history) == 2
    assert calc_with_history.last() == "2 * 3 = 6"


def test_failed_calculation_not_recorded(calc):
    with pytest.raises(ZeroDivisionError):
        calc.calculate("1 / 0")
    assert calc.history == []


# tmp_path is a built-in pytest fixture: a fresh temporary folder per test
def test_save_history_to_file(calc_with_history, tmp_path):
    file = tmp_path / "history.txt"
    file.write_text("\n".join(calc_with_history.history), encoding="utf-8")
    assert file.read_text(encoding="utf-8").splitlines() == ["1 + 1 = 2", "2 * 3 = 6"]


@pytest.mark.skip(reason="power operator not built yet")
def test_power(calc):
    assert calc.calculate("2 ** 3") == 8

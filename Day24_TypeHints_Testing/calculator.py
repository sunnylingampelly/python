"""
calculator.py - a small module we will TEST today.

It is used by:
  - test_calculator_unittest.py  (runs with the standard library)
  - test_calculator_pytest.py    (needs:  pip install pytest)
"""

type Number = int | float  # a type alias (Python 3.12+ 'type' statement)


def add(a: Number, b: Number) -> Number:
    return a + b


def subtract(a: Number, b: Number) -> Number:
    return a - b


def multiply(a: Number, b: Number) -> Number:
    return a * b


def divide(a: Number, b: Number) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def average(numbers: list[Number]) -> float:
    if not numbers:
        raise ValueError("average() needs at least one number")
    return sum(numbers) / len(numbers)


def is_even(n: int) -> bool:
    return n % 2 == 0


def parse_expression(text: str) -> float:
    """Calculate a simple expression like '3 + 4' or '10 / 2'.

    Format: <number> <operator> <number>, separated by spaces.
    Raises ValueError for bad input.
    """
    parts = text.split()
    if len(parts) != 3:
        raise ValueError(f"Expected 'a op b', got {text!r}")
    left, op, right = parts
    try:
        a, b = float(left), float(right)
    except ValueError:
        raise ValueError(f"Not a number in {text!r}") from None

    operations = {"+": add, "-": subtract, "*": multiply, "/": divide}
    if op not in operations:
        raise ValueError(f"Unknown operator {op!r}")
    return operations[op](a, b)


class Calculator:
    """A calculator that remembers its history."""

    def __init__(self) -> None:
        self.history: list[str] = []

    def calculate(self, expression: str) -> float:
        result = parse_expression(expression)
        self.history.append(f"{expression} = {result:g}")
        return result

    def last(self) -> str | None:
        return self.history[-1] if self.history else None

    def clear(self) -> None:
        self.history.clear()


if __name__ == "__main__":
    calc = Calculator()
    for expr in ["3 + 4", "10 / 4", "2 * 8"]:
        print(expr, "=", calc.calculate(expr))
    print("History:", calc.history)

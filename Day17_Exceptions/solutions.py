"""
Day 17 - Solutions: Exceptions and Logging
Run: python solutions.py
"""

import logging
from pathlib import Path

DATA = Path(__file__).parent / "sample_data"
DATA.mkdir(exist_ok=True)

# Exercise 1 - basic try/except
print("\n--- Exercise 1 ---")
for text in ["10", "ten", "-3"]:
    try:
        print(int(text))
    except ValueError:
        print(f"'{text}' is not a number")

# Exercise 2 - return a default on IndexError
print("\n--- Exercise 2 ---")


def safe_get(items, index):
    try:
        return items[index]
    except IndexError:
        return "missing"


print(safe_get([1, 2, 3], 1))
print(safe_get([1, 2, 3], 9))

# Exercise 3 - all four blocks
print("\n--- Exercise 3 ---")
for value in [4, 0]:
    try:
        result = 100 / value
    except ZeroDivisionError:
        print("Cannot divide by zero")
    else:
        print("Result:", result)
    finally:
        print("Done with", value)

# Exercise 4 - separate excepts + raise
print("\n--- Exercise 4 ---")


def calculate(a, op, b):
    if op not in ("+", "-", "*", "/"):
        raise ValueError(f"unknown operator '{op}'")
    try:
        match op:
            case "+":
                return a + b
            case "-":
                return a - b
            case "*":
                return a * b
            case "/":
                return a / b
    except ZeroDivisionError:
        return "Error: division by zero"
    except TypeError:
        return "Error: wrong types"


print(calculate(5, "+", 3))
print(calculate(1, "/", 0))
print(calculate("a", "*", None))
try:
    print(calculate(1, "%", 2))
except ValueError as error:
    print("Error:", error)

# Exercise 5 - a tuple of exceptions
print("\n--- Exercise 5 ---")
products = [{"price": "10"}, {"name": "pen"}, {"price": "free"}, {"price": "2.5"}]
for product in products:
    try:
        print(round(float(product["price"]) * 1.2, 2))
    except (KeyError, ValueError) as error:
        print("Skipped:", type(error).__name__)

# Exercise 6 - raising built-in exceptions
print("\n--- Exercise 6 ---")


def set_temperature(celsius):
    # bool is a kind of int in Python, so we exclude it explicitly
    if not isinstance(celsius, (int, float)) or isinstance(celsius, bool):
        raise TypeError("temperature must be a number")
    if celsius < -273.15:
        raise ValueError("below absolute zero")
    return celsius * 9 / 5 + 32


for value in [100, -300, "hot"]:
    try:
        print(set_temperature(value))
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")

# Exercise 7 - catching a parent class
print("\n--- Exercise 7 ---")
lookups = [lambda: {"a": 1}["z"], lambda: [0][3]]
for lookup in lookups:
    try:
        lookup()
    except LookupError as error:
        print("Lookup problem:", type(error).__name__)

# Exercise 8 - custom exception
print("\n--- Exercise 8 ---")


class InvalidEmailError(Exception):
    """Raised when an email address is not valid."""


def check_email(email):
    if "@" not in email or "." not in email.split("@")[-1]:
        raise InvalidEmailError(f"Invalid email: {email}")
    return email.lower()


for email in ["Ana@Mail.com", "ana.mail.com"]:
    try:
        print(check_email(email))
    except InvalidEmailError as error:
        print(error)

# Exercise 9 - EAFP counting
print("\n--- Exercise 9 ---")
raw = ["3.14", "-2", "1e3", "abc", "", "7."]
valid = []
for text in raw:
    try:
        valid.append(float(text))
    except ValueError:
        pass          # OK here: we deliberately ignore invalid entries
print(len(valid), "valid numbers:", valid)

# Exercise 10 - chaining with "from"
print("\n--- Exercise 10 ---")


class ProfileError(Exception):
    """Problem with a user profile."""


def load_age(data):
    try:
        return int(data["age"])
    except (KeyError, ValueError) as error:
        raise ProfileError("Bad profile") from error


try:
    load_age({"age": "x"})
except ProfileError as error:
    print(f"{error} (caused by {type(error.__cause__).__name__})")

# Exercise 11 - logging to a file
print("\n--- Exercise 11 ---")
log_path = DATA / "exercise.log"
logging.basicConfig(
    filename=log_path,
    filemode="w",
    encoding="utf-8",
    level=logging.INFO,
    format="%(levelname)s:%(message)s",
    force=True,
)
orders = [(1, "3"), (2, "0"), (3, "two"), (4, "5")]
for number, qty_text in orders:
    try:
        qty = int(qty_text)
    except ValueError as error:
        logging.error("Order %s invalid: %s", number, error)
        continue
    if qty == 0:
        logging.warning("Order %s has zero quantity", number)
    else:
        logging.info("Order %s ok", number)
logging.shutdown()                     # make sure everything is written
print(log_path.read_text(encoding="utf-8"), end="")

# Exercise 12 - mini bank with an exception family
print("\n--- Exercise 12 ---")


class BankError(Exception):
    """Base class for bank errors."""


class InsufficientFundsError(BankError):
    pass


class InvalidAmountError(BankError):
    pass


def apply(balance, amount):
    """Apply one transaction and return the new balance (or raise)."""
    if not isinstance(amount, (int, float)) or amount == 0:
        raise InvalidAmountError("amount must be a non-zero number")
    if amount < 0 and -amount > balance:
        raise InsufficientFundsError(f"balance {balance} is too low")
    return balance + amount


def process(balance, transactions):
    for amount in transactions:
        try:
            balance = apply(balance, amount)
        except BankError as error:      # catches both children
            print(f"Skipped {amount}: {error}")
    return balance


transactions = [50, -30, 0, -500, "ten", 20]
print("Final balance:", process(100, transactions))

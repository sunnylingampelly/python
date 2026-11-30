"""
Day 17 - Exercises: Exceptions and Logging
Write your answer under each "# Your code here".
Run: python exercises.py
"""

import logging
from pathlib import Path

DATA = Path(__file__).parent / "sample_data"
DATA.mkdir(exist_ok=True)

print("Day 17 exercises - fill in the code below.")

# ---------------------------------------------------------------
# Exercise 1 (Easy)
# Try to convert each text to int. Print the number, or
# "'<text>' is not a number" if a ValueError happens.
texts = ["10", "ten", "-3"]
# Expected output:
# 10
# 'ten' is not a number
# -3
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 2 (Easy)
# Write safe_get(items, index) that returns items[index], or the
# string "missing" if the index does not exist (IndexError).
# Expected output for safe_get([1, 2, 3], 1) and safe_get([1, 2, 3], 9):
# 2
# missing
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 3 (Easy)
# Use try / except / else / finally to divide 100 by each value.
# Print "Result: X" in else, "Cannot divide by zero" in except,
# and "Done with <value>" in finally.
values = [4, 0]
# Expected output:
# Result: 25.0
# Done with 4
# Cannot divide by zero
# Done with 0
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 4 (Medium)
# Write calculate(a, op, b) for "+", "-", "*", "/".
# Catch ZeroDivisionError and TypeError SEPARATELY and return a
# message string. Raise ValueError for an unknown operator, and
# catch it OUTSIDE the function when you test it.
# Expected output:
# 8
# Error: division by zero
# Error: wrong types
# Error: unknown operator '%'
# Tests: calculate(5, "+", 3), calculate(1, "/", 0),
#        calculate("a", "*", None), calculate(1, "%", 2)
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 5 (Medium)
# Catch several exceptions in ONE except using a tuple.
# For each record, print the price with 20% tax, or
# "Skipped: <ExceptionName>" if the key is missing or the price is
# not a number.
products = [{"price": "10"}, {"name": "pen"}, {"price": "free"}, {"price": "2.5"}]
# Expected output:
# 12.0
# Skipped: KeyError
# Skipped: ValueError
# 3.0
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 6 (Medium)
# Write set_temperature(celsius) that:
#   - raises TypeError if celsius is not an int or float
#   - raises ValueError if celsius is below -273.15
#   - otherwise returns the value in Fahrenheit (c * 9 / 5 + 32)
# Test with 100, -300 and "hot", printing the result or the
# exception's type name and message.
# Expected output:
# 212.0
# ValueError: below absolute zero
# TypeError: temperature must be a number
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 7 (Medium)
# Use the hierarchy: catch BOTH a KeyError and an IndexError with a
# single "except LookupError". Run the two lookups below in a loop.
lookups = [lambda: {"a": 1}["z"], lambda: [0][3]]
# Expected output:
# Lookup problem: KeyError
# Lookup problem: IndexError
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 8 (Medium)
# Create a custom exception class InvalidEmailError(Exception).
# Write check_email(email) that raises it if the email has no "@"
# or no "." after the "@". Otherwise return the email in lowercase.
# Expected output for "Ana@Mail.com" and "ana.mail.com":
# ana@mail.com
# Invalid email: ana.mail.com
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 9 (Medium)
# EAFP vs LBYL: count how many of these strings can be converted
# to float, using EAFP (try/except).
raw = ["3.14", "-2", "1e3", "abc", "", "7."]
# Expected output:
# 4 valid numbers: [3.14, -2.0, 1000.0, 7.0]
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 10 (Hard)
# Re-raise and chain. Write load_age(data) that returns
# int(data["age"]). If that fails with KeyError or ValueError,
# raise a new custom exception ProfileError("Bad profile") FROM the
# original error. Test with {"age": "x"} and print the error and
# the type name of its __cause__.
# Expected output:
# Bad profile (caused by ValueError)
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 11 (Hard - mini challenge)
# Logging. Configure logging with basicConfig to write to
# DATA / "exercise.log" (mode "w", encoding "utf-8") at level INFO,
# with the format "%(levelname)s:%(message)s". Use force=True.
# Then process the orders below: log INFO "Order N ok" for a
# positive quantity, WARNING "Order N has zero quantity" for 0, and
# ERROR "Order N invalid: <message>" if int() fails.
# Finally call logging.shutdown(), read the log file and print it.
orders = [(1, "3"), (2, "0"), (3, "two"), (4, "5")]
# Expected output:
# INFO:Order 1 ok
# WARNING:Order 2 has zero quantity
# ERROR:Order 3 invalid: invalid literal for int() with base 10: 'two'
# INFO:Order 4 ok
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 12 (Hard - mini challenge)
# Mini bank. Create BankError(Exception) and two children:
# InsufficientFundsError and InvalidAmountError.
# Write process(balance, transactions) where transactions is a list
# of numbers (positive = deposit, negative = withdrawal).
#   - 0 or a non-number -> raise InvalidAmountError
#   - a withdrawal bigger than the balance -> InsufficientFundsError
# process() should SKIP bad transactions (catch BankError inside the
# loop), print a message for each problem, and return the final
# balance.
transactions = [50, -30, 0, -500, "ten", 20]
# Expected output (start balance 100):
# Skipped 0: amount must be a non-zero number
# Skipped -500: balance 120 is too low
# Skipped ten: amount must be a non-zero number
# Final balance: 140
# ---------------------------------------------------------------
# Your code here

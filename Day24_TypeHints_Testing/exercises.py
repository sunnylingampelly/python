"""
Day 24 - Exercises: type hints, testing, debugging
Write your code under each "# Your code here".
This file runs without errors as it is. Run:  python exercises.py

You do NOT need pytest for these exercises - we use the built-in unittest.
Use the helper run_tests(...) below to run your TestCase classes.
"""

import sys
import unittest
from collections.abc import Callable  # you will need this
from dataclasses import dataclass

from calculator import add, divide, is_even, parse_expression  # code to test


def run_tests(*test_classes: type[unittest.TestCase]) -> None:
    """Helper: run the given TestCase classes and print the report."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite(loader.loadTestsFromTestCase(c) for c in test_classes)
    unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(suite)


# ------------------------------------------------------------------
# Exercise 1 🟢 Easy - Add type hints
# Copy these functions and add type hints to ALL parameters and return
# values. Then print the __annotations__ of `area`.
#   def area(width, height): return width * height          (floats)
#   def shout(text, times): return text.upper() * times      (str, int)
#   def total(prices): return sum(prices)                    (list of floats)
#   def lookup(phonebook, name): return phonebook[name]      (dict str->str)
# Expected output:
#   {'width': <class 'float'>, 'height': <class 'float'>, 'return': <class 'float'>}
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 2 🟢 Easy - str | None
# Write get_initials(name: str) -> str | None that returns the initials
# in upper case ("ada lovelace" -> "AL"), or None if the name is empty
# or only spaces. Print the result for "ada lovelace" and "   ".
# Expected output:
#   AL
#   None
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 3 🟢 Easy - Callable
# Write apply_to_all(func, numbers) with proper type hints
# (func takes an int and returns an int; numbers is a list of ints;
# returns a list of ints).
#   print(apply_to_all(lambda n: n * n, [1, 2, 3]))
#   print(apply_to_all(abs, [-5, 3, -1]))
# Expected output:
#   [1, 4, 9]
#   [5, 3, 1]
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 4 🟢 Easy - Plain assert statements
# Write at least 4 assert statements that check add() and divide()
# from calculator.py (one of them should check a float result).
# If all pass, print "All asserts passed".
# Expected output:
#   All asserts passed
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 5 🟡 Medium - Type alias + dataclass
# Create:   type Inventory = dict[str, int]
# and a function restock(inventory: Inventory, item: str, amount: int) -> Inventory
# that returns a NEW dict with the amount added (item may be new).
# Raise ValueError if amount <= 0.
#   stock = {"apples": 5}
#   print(restock(stock, "apples", 3)); print(restock(stock, "pears", 2)); print(stock)
# Expected output:
#   {'apples': 8}
#   {'apples': 5, 'pears': 2}
#   {'apples': 5}
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 6 🟡 Medium - Your first unittest TestCase
# Write class TestIsEven(unittest.TestCase) for calculator.is_even with
# 3 tests: even numbers, odd numbers, zero and negative numbers.
# Use assertTrue / assertFalse. Then call run_tests(TestIsEven).
# Expected output (time will differ):
#   ...
#   ----------------------------------------------------------------------
#   Ran 3 tests in 0.000s
#
#   OK
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 7 🟡 Medium - setUp and assertRaises
# Here is a Stack class to test (don't change it):
class Stack:
    def __init__(self) -> None:
        self._items: list[int] = []

    def push(self, item: int) -> None:
        self._items.append(item)

    def pop(self) -> int:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> int | None:
        return self._items[-1] if self._items else None

    def __len__(self) -> int:
        return len(self._items)
# Write TestStack with setUp creating a new Stack, and tests for:
#   - a new stack has length 0 and peek() is None
#   - push then pop returns the same item (LIFO: push 1, 2 -> pop gives 2)
#   - pop on an empty stack raises IndexError
#   - peek does not remove the item
# Run it with run_tests(TestStack).
# Expected output:
#   ....
#   ----------------------------------------------------------------------
#   Ran 4 tests in 0.000s
#
#   OK
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 8 🟡 Medium - subTest for many cases
# Write TestParse with two tests for calculator.parse_expression:
#   - test_valid: use self.subTest for at least 4 (text, expected) cases
#   - test_invalid: use self.subTest + assertRaises(ValueError) for at
#     least 4 bad inputs (e.g. "1 +", "x * 2", "2 % 3", "")
# Run with run_tests(TestParse).
# Expected output:
#   ..
#   ----------------------------------------------------------------------
#   Ran 2 tests in 0.000s
#
#   OK
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 9 🟡 Medium - Debug from a traceback
# This function crashed with the traceback below. Read the traceback
# from the bottom, find the bug, and write a FIXED version
# average_age(people) that skips people without an "age" key.
#
#   def average_age(people):
#       total = 0
#       for person in people:
#           total += person["age"]
#       return total / len(people)
#
#   Traceback (most recent call last):
#     File "team.py", line 8, in <module>
#       print(average_age(team))
#     File "team.py", line 4, in average_age
#       total += person["age"]
#                ~~~~~~^^^^^^^
#   KeyError: 'age'
#
#   team = [{"name": "Ana", "age": 30}, {"name": "Bo"}, {"name": "Cy", "age": 40}]
#   print(average_age(team))
# Expected output:
#   35.0
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 10 🟡 Medium - TDD: fizzbuzz
# Do it the TDD way:
#   1. FIRST write TestFizzBuzz with tests for: 1 -> "1", 3 -> "Fizz",
#      5 -> "Buzz", 15 -> "FizzBuzz", 30 -> "FizzBuzz", 7 -> "7"
#   2. Run it -> it fails (RED) because fizzbuzz doesn't exist / is wrong
#   3. Write fizzbuzz(n: int) -> str until the tests pass (GREEN)
#   4. Clean up (REFACTOR) and run again
# Expected output in the end:
#   ......   (one dot per test you wrote)
#   Ran 6 tests in 0.000s
#   OK
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 11 🔴 Hard - Generics
# a) Write a generic function last[T](items: list[T]) -> T | None that
#    returns the last item, or None for an empty list.
# b) Write a generic dataclass Pair[K, V] with fields key: K, value: V
#    and a method swap() -> "Pair[V, K]" returning a new swapped Pair.
#    (Syntax:  @dataclass  class Pair[K, V]: ...)
#   print(last([1, 2, 3]), last([]), last(["x"]))
#   print(Pair("age", 30).swap())
# Expected output:
#   3 None x
#   Pair(key=30, value='age')
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 12 🔴 Hard - Mini challenge: tested password validator
# Write validate_password(password: str) -> list[str] that returns a
# list of problems (empty list = valid password). Rules:
#   - at least 8 characters        -> "too short"
#   - at least one digit           -> "no digit"
#   - at least one uppercase       -> "no uppercase"
#   - at least one lowercase       -> "no lowercase"
#   - no spaces                    -> "contains space"
# Then write TestPassword with AT LEAST 7 tests (one per rule, a valid
# password, and a password breaking several rules at once - check the
# whole list with assertEqual or assertCountEqual).
# Finally run it.
# Expected output:
#   .......
#   ----------------------------------------------------------------------
#   Ran 7 tests in 0.000s
#
#   OK
# ------------------------------------------------------------------
# Your code here


print("exercises.py ran without errors.")

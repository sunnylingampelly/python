"""
Day 24 - Solutions: type hints, testing, debugging
Run:  python solutions.py
"""

import sys
import unittest
from collections.abc import Callable
from dataclasses import dataclass

from calculator import add, divide, is_even, parse_expression


def run_tests(*test_classes: type[unittest.TestCase]) -> None:
    loader = unittest.TestLoader()
    suite = unittest.TestSuite(loader.loadTestsFromTestCase(c) for c in test_classes)
    unittest.TextTestRunner(stream=sys.stdout, verbosity=1).run(suite)


print("\n=== Exercise 1 ===")
def area(width: float, height: float) -> float:
    return width * height


def shout(text: str, times: int) -> str:
    return text.upper() * times


def total(prices: list[float]) -> float:
    return sum(prices)


def lookup(phonebook: dict[str, str], name: str) -> str:
    return phonebook[name]


print(area.__annotations__)


print("\n=== Exercise 2 ===")
def get_initials(name: str) -> str | None:
    words = name.split()
    if not words:
        return None
    return "".join(w[0].upper() for w in words)


print(get_initials("ada lovelace"))
print(get_initials("   "))


print("\n=== Exercise 3 ===")
def apply_to_all(func: Callable[[int], int], numbers: list[int]) -> list[int]:
    return [func(n) for n in numbers]


print(apply_to_all(lambda n: n * n, [1, 2, 3]))
print(apply_to_all(abs, [-5, 3, -1]))


print("\n=== Exercise 4 ===")
assert add(2, 3) == 5
assert add(-2, 2) == 0
assert divide(9, 3) == 3
assert abs(divide(1, 3) - 0.3333333) < 1e-6   # floats: compare with a tolerance
print("All asserts passed")


print("\n=== Exercise 5 ===")
type Inventory = dict[str, int]


def restock(inventory: Inventory, item: str, amount: int) -> Inventory:
    if amount <= 0:
        raise ValueError("amount must be positive")
    new_inventory = dict(inventory)  # copy: don't change the original
    new_inventory[item] = new_inventory.get(item, 0) + amount
    return new_inventory


stock = {"apples": 5}
print(restock(stock, "apples", 3))
print(restock(stock, "pears", 2))
print(stock)


print("\n=== Exercise 6 ===")
class TestIsEven(unittest.TestCase):
    def test_even_numbers(self):
        for n in (2, 4, 100):
            self.assertTrue(is_even(n))

    def test_odd_numbers(self):
        for n in (1, 3, 99):
            self.assertFalse(is_even(n))

    def test_zero_and_negative(self):
        self.assertTrue(is_even(0))
        self.assertTrue(is_even(-4))
        self.assertFalse(is_even(-3))


run_tests(TestIsEven)


print("\n=== Exercise 7 ===")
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


class TestStack(unittest.TestCase):
    def setUp(self):
        self.stack = Stack()  # fresh stack for every test

    def test_new_stack_is_empty(self):
        self.assertEqual(len(self.stack), 0)
        self.assertIsNone(self.stack.peek())

    def test_push_pop_is_lifo(self):
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.pop(), 2)
        self.assertEqual(self.stack.pop(), 1)

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            self.stack.pop()

    def test_peek_does_not_remove(self):
        self.stack.push(7)
        self.assertEqual(self.stack.peek(), 7)
        self.assertEqual(len(self.stack), 1)


run_tests(TestStack)


print("\n=== Exercise 8 ===")
class TestParse(unittest.TestCase):
    def test_valid(self):
        cases = [("1 + 1", 2), ("10 - 4", 6), ("3 * 5", 15), ("7 / 2", 3.5)]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(parse_expression(text), expected)

    def test_invalid(self):
        for bad in ["1 +", "x * 2", "2 % 3", ""]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    parse_expression(bad)


run_tests(TestParse)


print("\n=== Exercise 9 ===")
# The traceback's last line says KeyError: 'age' at line 4 -> one person
# has no "age" key. Fix: skip those people and divide by the number of
# people WITH an age (not len(people)!).
def average_age(people: list[dict]) -> float | None:
    ages = [p["age"] for p in people if "age" in p]
    if not ages:
        return None
    return sum(ages) / len(ages)


team = [{"name": "Ana", "age": 30}, {"name": "Bo"}, {"name": "Cy", "age": 40}]
print(average_age(team))


print("\n=== Exercise 10 ===")
# Step 1 (RED): tests written first
class TestFizzBuzz(unittest.TestCase):
    def test_plain_number(self):
        self.assertEqual(fizzbuzz(1), "1")

    def test_seven(self):
        self.assertEqual(fizzbuzz(7), "7")

    def test_fizz(self):
        self.assertEqual(fizzbuzz(3), "Fizz")

    def test_buzz(self):
        self.assertEqual(fizzbuzz(5), "Buzz")

    def test_fizzbuzz_15(self):
        self.assertEqual(fizzbuzz(15), "FizzBuzz")

    def test_fizzbuzz_30(self):
        self.assertEqual(fizzbuzz(30), "FizzBuzz")


# Step 3/4 (GREEN + REFACTOR): the final implementation
def fizzbuzz(n: int) -> str:
    result = ("Fizz" if n % 3 == 0 else "") + ("Buzz" if n % 5 == 0 else "")
    return result or str(n)


run_tests(TestFizzBuzz)


print("\n=== Exercise 11 ===")
def last[T](items: list[T]) -> T | None:
    return items[-1] if items else None


@dataclass
class Pair[K, V]:
    key: K
    value: V

    def swap(self) -> "Pair[V, K]":
        return Pair(self.value, self.key)


print(last([1, 2, 3]), last([]), last(["x"]))
print(Pair("age", 30).swap())


print("\n=== Exercise 12 ===")
def validate_password(password: str) -> list[str]:
    problems: list[str] = []
    if len(password) < 8:
        problems.append("too short")
    if not any(ch.isdigit() for ch in password):
        problems.append("no digit")
    if not any(ch.isupper() for ch in password):
        problems.append("no uppercase")
    if not any(ch.islower() for ch in password):
        problems.append("no lowercase")
    if " " in password:
        problems.append("contains space")
    return problems


class TestPassword(unittest.TestCase):
    def test_valid_password(self):
        self.assertEqual(validate_password("Secret123"), [])

    def test_too_short(self):
        self.assertIn("too short", validate_password("Ab1"))

    def test_no_digit(self):
        self.assertIn("no digit", validate_password("NoDigitsHere"))

    def test_no_uppercase(self):
        self.assertIn("no uppercase", validate_password("lowercase123"))

    def test_no_lowercase(self):
        self.assertIn("no lowercase", validate_password("UPPERCASE123"))

    def test_contains_space(self):
        self.assertIn("contains space", validate_password("Has Space 123"))

    def test_many_problems(self):
        self.assertCountEqual(validate_password("abc"),
                              ["too short", "no digit", "no uppercase"])


run_tests(TestPassword)

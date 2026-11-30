"""
Day 24 - Type hints, testing (unittest + pytest ideas), debugging
Run:  python examples.py

This file never stops for input. The breakpoint() demo is only shown as
text - copy it into your own file to try the debugger.
"""

import io
import logging
import sys
import traceback
import unittest
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Optional, Union, get_type_hints


# ------------------------------------------------------------------
print("\n=== 1. Basic type hints ===")
# ------------------------------------------------------------------
def greet(name: str, times: int = 1) -> str:
    return ("Hello " + name + "! ") * times


age: int = 30
price: float = 9.99
print(greet("Ana", 2))
print("Annotations of greet:", greet.__annotations__)
# Python does NOT check hints at runtime:
print("greet(5) is NOT stopped by the hint; it fails later, inside the function:")
try:
    greet(5)  # type: ignore[arg-type]
except TypeError as e:
    print("  TypeError:", e)


# ------------------------------------------------------------------
print("\n=== 2. Collection types ===")
# ------------------------------------------------------------------
scores: list[int] = [90, 85, 77]
point: tuple[float, float] = (1.5, 2.0)
row: tuple[int, ...] = (1, 2, 3, 4)
tags: set[str] = {"python", "code"}
ages: dict[str, int] = {"Ana": 30, "Bo": 25}
matrix: list[list[int]] = [[1, 2], [3, 4]]


def average(values: list[float]) -> float:
    return sum(values) / len(values)


def count_words(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


print("average:", average([1, 2, 3, 4]))
print("count_words:", count_words("the cat and the hat"))


# ------------------------------------------------------------------
print("\n=== 3. Optional / Union with X | None ===")
# ------------------------------------------------------------------
def find_user(user_id: int) -> str | None:
    users = {1: "Ana", 2: "Bo"}
    return users.get(user_id)


def to_number(value: int | float | str) -> float:
    return float(value)


def find_user_old(user_id: int) -> Optional[str]:  # old style, same meaning
    return find_user(user_id)


def to_number_old(value: Union[int, float, str]) -> float:  # old style
    return float(value)


for uid in (1, 3):
    user = find_user(uid)
    if user is None:          # always handle the None case!
        print(f"user {uid}: not found")
    else:
        print(f"user {uid}: {user.upper()}")
print("to_number:", to_number("3.5"), to_number(2), to_number_old(7))


# ------------------------------------------------------------------
print("\n=== 4. Callable, aliases, Any ===")
# ------------------------------------------------------------------
def apply_twice(func: Callable[[int], int], value: int) -> int:
    return func(func(value))


type Point = tuple[float, float]        # 3.12+ type statement
type Handler = Callable[[str], None]


def distance(a: Point, b: Point) -> float:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def run_handlers(message: str, handlers: list[Handler]) -> None:
    for handler in handlers:
        handler(message)


def log_anything(value: Any) -> None:
    print("  log:", value)


print("apply_twice:", apply_twice(lambda x: x * 3, 2))
print("distance:", distance((0, 0), (3, 4)))
run_handlers("hello", [print, lambda m: print("  upper:", m.upper())])
log_anything({"a": 1})
print("Point alias value:", Point.__value__)


# ------------------------------------------------------------------
print("\n=== 5. Classes and generics ===")
# ------------------------------------------------------------------
@dataclass
class Book:
    title: str
    pages: int
    tags: list[str]


def longest(books: list[Book]) -> Book:
    return max(books, key=lambda b: b.pages)


def first[T](items: list[T]) -> T:
    return items[0]


class Box[T]:
    def __init__(self, item: T) -> None:
        self.item = item

    def get(self) -> T:
        return self.item


books = [Book("Dune", 600, ["sci-fi"]), Book("Emma", 450, ["classic"])]
print("longest:", longest(books).title)
print("first:", first([10, 20]), first(["a", "b"]))
print("Box:", Box(3.14).get())
print("type hints of Book:", get_type_hints(Book))


# ------------------------------------------------------------------
print("\n=== 6. What mypy would say (explained, not run) ===")
# ------------------------------------------------------------------
print("  def double(n: int) -> int:")
print("      return n * 2")
print('  double("5")')
print("  $ mypy my_program.py")
print('  my_program.py:3: error: Argument 1 to "double" has incompatible type "str"; expected "int"  [arg-type]')


# ------------------------------------------------------------------
print("\n=== 7. unittest: writing and running tests from code ===")
# ------------------------------------------------------------------
class ShoppingCart:
    def __init__(self) -> None:
        self.items: dict[str, float] = {}

    def add(self, name: str, price: float) -> None:
        if price < 0:
            raise ValueError("price must be >= 0")
        self.items[name] = price

    def total(self) -> float:
        return sum(self.items.values())


class TestShoppingCart(unittest.TestCase):
    def setUp(self) -> None:          # fresh cart for every test
        self.cart = ShoppingCart()

    def test_empty_cart_total_is_zero(self) -> None:
        self.assertEqual(self.cart.total(), 0)

    def test_add_items(self) -> None:
        self.cart.add("apple", 0.5)
        self.cart.add("bread", 2.25)
        self.assertAlmostEqual(self.cart.total(), 2.75)
        self.assertIn("apple", self.cart.items)

    def test_negative_price_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.cart.add("bad", -1)

    def test_this_one_fails_on_purpose(self) -> None:
        self.cart.add("tea", 3)
        self.assertEqual(self.cart.total(), 4, "deliberate failure to show the output")


# Run the tests and capture the report (normally you use: python -m unittest)
suite = unittest.TestLoader().loadTestsFromTestCase(TestShoppingCart)
stream = io.StringIO()
result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
print(stream.getvalue())
print(f"Ran {result.testsRun} tests, failures: {len(result.failures)}, errors: {len(result.errors)}")


# ------------------------------------------------------------------
print("\n=== 8. TDD walkthrough: is_palindrome (Red -> Green -> Refactor) ===")
# ------------------------------------------------------------------
def run_checks(func: Callable[[str], bool], cases: list[tuple[str, bool]]) -> None:
    """Tiny test runner: prints PASS/FAIL for each case."""
    for text, expected in cases:
        try:
            ok = func(text) is expected
        except Exception as e:  # show crashes as failures
            ok = False
            text = f"{text} ({type(e).__name__})"
        print(f"  {'PASS' if ok else 'FAIL'}: {text!r} -> expected {expected}")


tests = [("level", True), ("hello", False), ("Never odd or even", True),
         ("A man, a plan, a canal: Panama!", True), ("", True)]


def is_palindrome_v1(text: str) -> bool:     # GREEN for the first test only
    return text == text[::-1]


def is_palindrome_v2(text: str) -> bool:     # handles case and spaces
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


def is_palindrome(text: str) -> bool:        # REFACTOR: all punctuation too
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]


for version in (is_palindrome_v1, is_palindrome_v2, is_palindrome):
    print(f"{version.__name__}:")
    run_checks(version, tests)


# ------------------------------------------------------------------
print("\n=== 9. Reading a traceback ===")
# ------------------------------------------------------------------
def total_price(cart: list[dict[str, float]]) -> float:
    total = 0.0
    for item in cart:
        total += item["price"] * item["qty"]
    return total


cart = [{"price": 2.5, "qty": 2}, {"price": 1.0}]  # second item has no "qty"!
try:
    total_price(cart)
except KeyError:
    print("Full traceback (read it from the BOTTOM up):")
    print(traceback.format_exc())


# ------------------------------------------------------------------
print("=== 10. Print debugging and logging.debug ===")
# ------------------------------------------------------------------
def total_price_debug(cart: list[dict[str, float]]) -> float:
    total = 0.0
    for item in cart:
        print(f"  DEBUG {item=} {total=}")   # the = shows name and value
        total += item["price"] * item.get("qty", 1)
    return total


print("result:", total_price_debug(cart))

logging.basicConfig(level=logging.DEBUG, format="  %(levelname)s %(funcName)s: %(message)s",
                    stream=sys.stdout)  # stdout so the order matches the prints
log = logging.getLogger("shop")


def total_price_logged(cart: list[dict[str, float]]) -> float:
    total = 0.0
    for item in cart:
        log.debug("item=%s total=%s", item, total)
        total += item["price"] * item.get("qty", 1)
    return total


print("result:", total_price_logged(cart))
log.setLevel(logging.WARNING)            # turn debug messages off with one line
print("result (debug off):", total_price_logged(cart))


# ------------------------------------------------------------------
print("\n=== 11. breakpoint() / pdb (shown, not run) ===")
# ------------------------------------------------------------------
print("""  Put this in a file and run it:

      def total_price(cart):
          total = 0
          for item in cart:
              breakpoint()          # program pauses here, (Pdb) prompt appears
              total += item["price"] * item["qty"]
          return total

  At the (Pdb) prompt try:  p item   n   p total   s   l   w   c   q
  Or start a whole script in the debugger:  python -m pdb my_script.py""")

"""
Day 20 - Exercises: dunder methods, @property, class/static methods,
dataclasses, Enum
Write your code under each "# Your code here".
This file runs without errors as it is. Run:  python exercises.py
"""

from dataclasses import dataclass, field  # you will need these
from enum import Enum, auto


# ------------------------------------------------------------------
# Exercise 1 🟢 Easy - __str__ and __repr__
# Class Card(rank, suit). __str__ returns "<rank> of <suit>",
# __repr__ returns "Card('<rank>', '<suit>')".
#   c = Card("Ace", "Spades")
#   print(c); print(repr(c)); print([c])
# Expected output:
#   Ace of Spades
#   Card('Ace', 'Spades')
#   [Card('Ace', 'Spades')]
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 2 🟢 Easy - __len__, __getitem__, __contains__
# Class Deck that holds a list of strings given to __init__.
# Make len(deck), deck[i] and "x" in deck work.
#   deck = Deck(["A", "K", "Q", "J"])
#   print(len(deck), deck[0], deck[-1], "Q" in deck, "2" in deck)
# Expected output:
#   4 A J True False
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 3 🟢 Easy - @property (read-only computed)
# Class Circle(radius) with a read-only property `area` (use 3.14159)
# and a read-only property `diameter`.
#   c = Circle(2); print(c.diameter, round(c.area, 2))
#   c.radius = 3; print(c.diameter)
# Expected output:
#   4 12.57
#   6
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 4 🟢 Easy - Simple dataclass
# Create a dataclass Movie with title (str), year (int), rating (float = 0.0).
#   m1 = Movie("Inception", 2010, 8.8)
#   m2 = Movie("Inception", 2010, 8.8)
#   print(m1); print(m1 == m2); print(Movie("Up", 2009))
# Expected output:
#   Movie(title='Inception', year=2010, rating=8.8)
#   True
#   Movie(title='Up', year=2009, rating=0.0)
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 5 🟡 Medium - Property with validation
# Class BankAccount(owner, balance=0). Property `balance` with a setter
# that raises ValueError("Balance cannot be negative") for values < 0.
# Methods deposit(amount) and withdraw(amount) change self.balance
# (so they use the setter automatically!).
#   acc = BankAccount("Sam", 100); acc.deposit(50); acc.withdraw(30)
#   print(acc.balance)
#   try acc.withdraw(500) -> print the error
# Expected output:
#   120
#   Balance cannot be negative
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 6 🟡 Medium - Vector operator overloading
# Class Vector(x, y) supporting: +, -, * by a number (both v*2 and 2*v),
# == and abs() (length). __repr__ -> "Vector(x, y)".
#   a, b = Vector(2, 3), Vector(1, 1)
#   print(a + b, a - b, a * 2, 2 * a)
#   print(abs(Vector(6, 8)), a == Vector(2, 3))
# Expected output:
#   Vector(3, 4) Vector(1, 2) Vector(4, 6) Vector(4, 6)
#   10.0 True
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 7 🟡 Medium - Sorting with __lt__ and __eq__
# Class Student(name, grade). Implement __eq__ (same name and grade)
# and __lt__ (compare by grade). __repr__ -> "Student(name, grade)"
# Sort [Student("Ana", 88), Student("Bo", 95), Student("Cy", 72)]
# and print the sorted list and max().
# Expected output:
#   [Student(Cy, 72), Student(Ana, 88), Student(Bo, 95)]
#   Student(Bo, 95)
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 8 🟡 Medium - @classmethod and @staticmethod
# Class Date with day, month, year.
#   @classmethod from_string("24-12-2026") -> Date
#   @staticmethod is_valid("31-02-2026") -> False / ("24-12-2026") -> True
#     (simple rule: day 1..31, month 1..12 is enough... but bonus if you
#      use datetime to check properly; Feb 31 must be False)
#   __str__ -> "2026/12/24"
# Expected output:
#   2026/12/24
#   True
#   False
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 9 🟡 Medium - Dataclass with default_factory, frozen, order
# a) Dataclass ShoppingList(owner: str, items: list[str] = <empty list>)
#    with method add(item). Show that two lists do NOT share items.
# b) Frozen + ordered dataclass Score(points: int, player: str).
#    Sort [Score(50, "Ana"), Score(80, "Bo"), Score(50, "Al")]
# Expected output:
#   ['milk'] []
#   [Score(points=50, player='Al'), Score(points=50, player='Ana'), Score(points=80, player='Bo')]
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 10 🟡 Medium - Enum
# Create Enum TrafficLight with RED, YELLOW, GREEN (use auto()).
# Write a function next_light(light) that returns the next light:
# RED -> GREEN -> YELLOW -> RED. Start at RED and print 4 steps.
# Expected output:
#   RED
#   GREEN
#   YELLOW
#   RED
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 11 🔴 Hard - Money class
# Class Money(amount, currency="EUR"):
#   + between Money of same currency (ValueError if different)
#   * by a number (and number * Money)
#   sum() of a list of Money must work (__radd__)
#   == and < comparisons (same currency)
#   __str__ -> "12.50 EUR"
#   classmethod from_string("12.50 USD")
#   prices = [Money(10), Money(2.5), Money(7.25)]
#   print(sum(prices)); print(Money(3) * 3); print(2 * Money(1.25))
#   print(Money.from_string("12.50 USD"))
#   print(Money(5) < Money(7), Money(5) == Money(5.0))
#   try Money(1, "EUR") + Money(1, "USD") -> print error
# Expected output:
#   19.75 EUR
#   9.00 EUR
#   2.50 EUR
#   12.50 USD
#   True True
#   Cannot combine EUR and USD
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 12 🔴 Hard - Mini challenge: Inventory with dataclasses + Enum
# Enum Category: FOOD, TECH, BOOKS (values "food", "tech", "books").
# Dataclass Item(name: str, price: float, qty: int, category: Category)
#   with __post_init__ raising ValueError if price < 0 or qty < 0,
#   and a property total_value (price * qty).
# Class Inventory (normal class) that holds items and supports:
#   len(inv), "name" in inv, iteration (for item in inv),
#   inv["name"] -> the Item (KeyError if missing),
#   by_category(cat) -> list of names,
#   total_value property -> sum of all items.
# Data: Apple 0.5 x 100 FOOD, Laptop 900 x 2 TECH, Novel 12 x 10 BOOKS,
#       Mouse 25 x 4 TECH
# Expected output:
#   4 True False
#   Laptop 1800
#   ['Laptop', 'Mouse']
#   Total value: 2070.00
#   Error: price and qty must be >= 0
# ------------------------------------------------------------------
# Your code here


print("exercises.py ran without errors.")

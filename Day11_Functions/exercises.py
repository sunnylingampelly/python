"""
Day 11 - Functions: exercises
Each exercise has a function "stub" with `pass`. Replace `pass` with your
code. The test lines below each stub print the results - until you write
your code they will print None (that's OK, the file still runs).
Run often:  python exercises.py

Difficulty:  🟢 Easy   🟡 Medium   🔴 Hard
Remember: write a docstring for every function!
"""

print("Day 11 exercises - functions")

# ---------------------------------------------------------------
# Exercise 1 🟢 - Celsius to Fahrenheit
# Write celsius_to_fahrenheit(c) that RETURNS c * 9 / 5 + 32.
# Expected output:
#   0 C = 32.0 F
#   100 C = 212.0 F
#   -40 C = -40.0 F


def celsius_to_fahrenheit(c):
    # Your code here
    pass


for c in (0, 100, -40):
    print(f"{c} C = {celsius_to_fahrenheit(c)} F")


# ---------------------------------------------------------------
# Exercise 2 🟢 - Is it even?
# Write is_even(n) that returns True if n is even, otherwise False.
# Expected output:
#   True False True


def is_even(n):
    # Your code here
    pass


print(is_even(4), is_even(7), is_even(0))


# ---------------------------------------------------------------
# Exercise 3 🟢 - Default greeting
# Write greet(name, greeting="Hello", punctuation="!") that returns the text.
# Expected output:
#   Hello, Ana!
#   Hi, Ben!
#   Welcome, Cy?


def greet(name, greeting="Hello", punctuation="!"):
    # Your code here
    pass


print(greet("Ana"))
print(greet("Ben", "Hi"))
print(greet("Cy", punctuation="?", greeting="Welcome"))


# ---------------------------------------------------------------
# Exercise 4 🟢 - Stats with multiple return values
# Write stats(numbers) that returns (minimum, maximum, average) in ONE return.
# The average must be rounded to 2 decimals.
# Expected output:
#   min=3 max=15 avg=8.67


def stats(numbers):
    # Your code here
    pass


result = stats([8, 3, 15])
print(result)   # after you finish, change this to unpack:  low, high, avg = stats(...)
# Expected after unpacking: min=3 max=15 avg=8.67


# ---------------------------------------------------------------
# Exercise 5 🟡 - *args
# Write average(*numbers) that returns the average of any amount of
# numbers. If no numbers are given, return 0.
# Expected output:
#   4.0
#   10.0
#   0


def average(*numbers):
    # Your code here
    pass


print(average(2, 4, 6))
print(average(10))
print(average())


# ---------------------------------------------------------------
# Exercise 6 🟡 - **kwargs
# Write build_url(base, **params) that builds a URL with query parameters.
# Expected output:
#   https://shop.com/search?q=shoes&size=42&color=red
#   https://shop.com/home


def build_url(base, **params):
    # Your code here
    pass


print(build_url("https://shop.com/search", q="shoes", size=42, color="red"))
print(build_url("https://shop.com/home"))


# ---------------------------------------------------------------
# Exercise 7 🟡 - Fix the mutable default bug
# This function has a bug: the second call still contains "urgent".
# Rewrite add_tag correctly (keep the same name and parameters).
# Expected output:
#   ['urgent']
#   ['later']


def add_tag(tag, tags=[]):
    # Your code here (fix the bug)
    tags.append(tag)
    return tags


print(add_tag("urgent"))
print(add_tag("later"))


# ---------------------------------------------------------------
# Exercise 8 🟡 - Keyword-only parameters
# Write format_price(amount, *, currency="EUR", decimals=2) that returns
# a string like "12.50 EUR". currency and decimals must be keyword-only.
# Expected output:
#   12.50 EUR
#   1999 JPY
#   7.125 USD


def format_price(amount, *, currency="EUR", decimals=2):
    # Your code here
    pass


print(format_price(12.5))
print(format_price(1999, currency="JPY", decimals=0))
print(format_price(7.125, decimals=3, currency="USD"))


# ---------------------------------------------------------------
# Exercise 9 🟡 - Calculator with a dict of functions
# Write four small functions (add, sub, mul, div) and a dict OPS that
# maps "+", "-", "*", "/" to them. Then write calculate(a, op, b) that
# uses the dict. Unknown operator -> return "Unknown operator".
# Division by zero -> return "Cannot divide by zero".
# Expected output:
#   13
#   7
#   30
#   Cannot divide by zero
#   Unknown operator


def calculate(a, op, b):
    # Your code here (you can also define add, sub, mul, div and OPS above this)
    pass


print(calculate(10, "+", 3))
print(calculate(10, "-", 3))
print(calculate(10, "*", 3))
print(calculate(10, "/", 0))
print(calculate(10, "^", 3))


# ---------------------------------------------------------------
# Exercise 10 🔴 - Password checker
# Write check_password(password) that returns a LIST of problems:
#   "too short" (fewer than 8 chars), "no digit", "no uppercase",
#   "no lowercase". Return an empty list if the password is strong.
# Write a docstring!
# Expected output:
#   abc -> ['too short', 'no digit', 'no uppercase']
#   password123 -> ['no uppercase']
#   Secret2026 -> []


def check_password(password):
    # Your code here
    pass


for pw in ("abc", "password123", "Secret2026"):
    print(pw, "->", check_password(pw))


# ---------------------------------------------------------------
# Exercise 11 🔴 Mini-challenge - Bank account with nonlocal
# Write make_account(balance) that returns TWO functions: deposit(amount)
# and withdraw(amount). Both change the SAME balance (use nonlocal) and
# return the new balance. withdraw must return "Insufficient funds" if
# the amount is bigger than the balance (and not change the balance).
# Expected output:
#   150
#   120
#   Insufficient funds
#   120


def make_account(balance):
    # Your code here
    pass


account = make_account(100)
print(account)  # after you finish, replace this line with the code below:
# deposit, withdraw = make_account(100)
# print(deposit(50))
# print(withdraw(30))
# print(withdraw(500))
# print(deposit(0))


# ---------------------------------------------------------------
# Exercise 12 🔴 Mini-challenge - Pure report function
# Write make_report(orders, *, min_total=0) that is PURE (no printing, no
# changing the input). orders is a list of dicts with "customer" and
# "amount". It returns a dict: customer -> total amount, only for
# customers whose total >= min_total, sorted by total (highest first).
# Expected output:
#   {'Ana': 170, 'Cy': 90, 'Ben': 60}
#   {'Ana': 170, 'Cy': 90}
#   orders unchanged: True


def make_report(orders, *, min_total=0):
    # Your code here
    pass


orders = [
    {"customer": "Ana", "amount": 120},
    {"customer": "Ben", "amount": 60},
    {"customer": "Ana", "amount": 50},
    {"customer": "Cy", "amount": 90},
]
orders_before = [dict(o) for o in orders]
print(make_report(orders))
print(make_report(orders, min_total=80))
print("orders unchanged:", orders == orders_before)

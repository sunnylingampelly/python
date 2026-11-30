"""
Day 12 - Advanced Functions: exercises
Replace `pass` / the placeholder lines with your code. Until you do,
some lines print None or [] - that's OK, the file still runs.
Run often:  python exercises.py

Difficulty:  🟢 Easy   🟡 Medium   🔴 Hard
Rule for today: no list comprehensions yet (that's tomorrow!) -
practise lambda, map, filter, sorted, reduce, any, all and recursion.
"""

from functools import reduce

print("Day 12 exercises - advanced functions")

# ---------------------------------------------------------------
# Exercise 1 🟢 - lambda
# Create a lambda `area` that takes width and height and returns the area.
# Expected output:
#   12
area = None   # replace None with your lambda
# print(area(3, 4))   # uncomment when ready


# ---------------------------------------------------------------
# Exercise 2 🟢 - Sort by a field
# Sort the cities by population (largest first) and print only their names.
# Expected output:
#   ['Tokyo', 'Delhi', 'Lagos', 'Lisbon']
cities = [("Lisbon", 0.5), ("Tokyo", 37.4), ("Lagos", 15.4), ("Delhi", 32.9)]
# Your code here


# ---------------------------------------------------------------
# Exercise 3 🟢 - map
# Convert the temperatures from Celsius to Fahrenheit with map + lambda.
# Expected output:
#   [32.0, 68.0, 98.6, 212.0]
celsius = [0, 20, 37, 100]
# Your code here


# ---------------------------------------------------------------
# Exercise 4 🟢 - filter
# Keep only the valid emails (they contain "@" and end with ".com").
# Expected output:
#   ['ana@mail.com', 'cy@work.com']
emails = ["ana@mail.com", "ben.mail.com", "cy@work.com", "dee@site.org"]
# Your code here


# ---------------------------------------------------------------
# Exercise 5 🟡 - any / all
# a) Print True if ALL the products are in stock (stock > 0).
# b) Print True if ANY product costs more than 100.
# c) Print the names of out-of-stock products (use filter + map).
# Expected output:
#   All in stock: False
#   Any expensive: True
#   Out of stock: ['Cable']
products = [
    {"name": "Phone", "price": 699, "stock": 4},
    {"name": "Cable", "price": 9, "stock": 0},
    {"name": "Case", "price": 19, "stock": 12},
]
# Your code here


# ---------------------------------------------------------------
# Exercise 6 🟡 - reduce
# a) Use reduce to find the product of all numbers.
# b) Use reduce to turn a list of digits into one number: [4, 0, 9, 6] -> 4096
#    (hint: acc * 10 + digit)
# Expected output:
#   Product: 120
#   Number: 4096
numbers = [1, 2, 3, 4, 5]
digits = [4, 0, 9, 6]
# Your code here


# ---------------------------------------------------------------
# Exercise 7 🟡 - Leaderboard (two-level sort)
# Sort players by score (highest first). If two players have the same
# score, sort them by name (A-Z). Print "rank. name score".
# Expected output:
#   1. Cy 950
#   2. Ana 870
#   3. Dee 870
#   4. Ben 640
players = [("Dee", 870), ("Ben", 640), ("Cy", 950), ("Ana", 870)]
# Your code here


# ---------------------------------------------------------------
# Exercise 8 🟡 - Recursion: power and sum of a list
# Write power(base, exp) recursively (no ** allowed!) and
# list_sum(items) recursively (no sum() and no loops!).
# Hint for list_sum: items[0] + list_sum(items[1:])
# Expected output:
#   1024
#   1
#   15
#   0


def power(base, exp):
    # Your code here
    pass


def list_sum(items):
    # Your code here
    pass


print(power(2, 10))
print(power(7, 0))
print(list_sum([1, 2, 3, 4, 5]))
print(list_sum([]))


# ---------------------------------------------------------------
# Exercise 9 🟡 - Recursion: palindrome and reverse
# Write is_palindrome(text) and reverse_text(text) recursively.
# Ignore case for the palindrome check.
# Expected output:
#   True
#   False
#   nohtyP


def is_palindrome(text):
    # Your code here
    pass


def reverse_text(text):
    # Your code here
    pass


print(is_palindrome("Racecar"))
print(is_palindrome("Python"))
print(reverse_text("Python"))


# ---------------------------------------------------------------
# Exercise 10 🔴 - Flatten a nested list (recursion)
# Write flatten(items) that returns a flat list of all values,
# no matter how deep the nesting is.
# Expected output:
#   [1, 2, 3, 4, 5, 6, 7]


def flatten(items):
    # Your code here
    pass


print(flatten([1, [2, [3, 4]], [[5], 6], 7]))


# ---------------------------------------------------------------
# Exercise 11 🔴 Mini-challenge - Closure: discount factory and rate limiter
# a) make_discount(percent) returns a function that applies that discount
#    to a price (rounded to 2 decimals).
# b) make_limiter(max_calls) returns a function that returns "OK" the
#    first max_calls times it is called, then "Limit reached".
# Expected output:
#   80.0
#   67.5
#   OK OK OK Limit reached Limit reached


def make_discount(percent):
    # Your code here
    pass


def make_limiter(max_calls):
    # Your code here
    pass


# Uncomment when ready:
# black_friday = make_discount(20)
# staff = make_discount(32.5)
# print(black_friday(100))
# print(staff(100))
# api = make_limiter(3)
# print(api(), api(), api(), api(), api())


# ---------------------------------------------------------------
# Exercise 12 🔴 Mini-challenge - Build a data pipeline
# Write pipeline(*funcs) that returns ONE new function. That function
# takes a value and passes it through every function in order.
#   clean = pipeline(str.strip, str.lower, lambda s: s.replace(" ", "-"))
#   clean("  Hello World  ")  ->  "hello-world"
# Bonus: write it with reduce.
# Then write a "logger" wrapper: log_calls(func) returns a new
# function that prints "calling <name> with <args>" and then returns
# the result of func.
# Expected output:
#   hello-world
#   my-blog-post-title
#   calling add with (2, 3)
#   5


def pipeline(*funcs):
    # Your code here
    pass


def log_calls(func):
    # Your code here
    pass


# Uncomment when ready:
# slugify = pipeline(str.strip, str.lower, lambda s: s.replace(" ", "-"))
# print(slugify("  Hello World  "))
# print(slugify("My Blog Post Title"))
# def add(a, b):
#     return a + b
# logged_add = log_calls(add)
# print(logged_add(2, 3))

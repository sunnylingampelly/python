"""
Day 18 - Exercises: OOP Basics
Write your answer under each "# Your code here".
Run: python exercises.py
"""

print("Day 18 exercises - fill in the code below.")

# ---------------------------------------------------------------
# Exercise 1 (Easy)
# Create a class Book with __init__(self, title, author, pages).
# Create two books and print their titles and pages.
# Expected output:
# Dune 412
# Emma 474
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 2 (Easy)
# Create a class Rectangle with width and height, and methods
# area() and perimeter(). Test with a 4 x 3 rectangle.
# Expected output:
# Area: 12
# Perimeter: 14
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 3 (Easy)
# Create a class Counter with an attribute value (start 0) and
# methods increment(), decrement() (never below 0) and reset().
# Call: increment x3, decrement x1, print value; decrement x5,
# print value; reset, print value.
# Expected output:
# 2
# 0
# 0
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 4 (Easy)
# Add __str__ and __repr__ to a class Point(x, y).
# __str__ -> "(3, 4)"      __repr__ -> "Point(x=3, y=4)"
# Print a point, its repr, and a list of two points.
# Expected output:
# (3, 4)
# Point(x=3, y=4)
# [Point(x=3, y=4), Point(x=0, y=0)]
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 5 (Medium)
# Create a class Employee with a CLASS attribute company = "PyCorp"
# and a class attribute headcount that increases each time an
# Employee is created. Instance attributes: name, salary.
# Add a method raise_salary(percent).
# Create 3 employees, give the first one a 10% raise.
# Expected output:
# PyCorp 3
# Ana 55000.0
# ---------------------------------------------------------------
# Your code here
# (use salaries 50000, 42000, 61000 for Ana, Bob and Chen)


# ---------------------------------------------------------------
# Exercise 6 (Medium)
# Create a class Temperature that stores celsius. Add methods
# to_fahrenheit() and to_kelvin(), and a method is_freezing()
# that returns True if celsius <= 0.
# Test with -5 and 25.
# Expected output:
# -5 C = 23.0 F = 268.15 K, freezing: True
# 25 C = 77.0 F = 298.15 K, freezing: False
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 7 (Medium)
# Create a class Playlist with a name and an empty list of songs
# (created in __init__!). Methods: add(song), remove(song) (print
# "Not found: <song>" if missing), and __str__ that returns
# "<name>: <n> songs". Show that two playlists don't share songs.
# Expected output:
# Chill: 2 songs
# Party: 0 songs
# Not found: Song X
# Chill: 1 songs
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 8 (Medium)
# Show mutability: create a Counter-like object c (use any class
# with an attribute value = 0). Do d = c, then d.value = 99.
# Print c.value and whether c is d. Then write a function
# reset_obj(obj) that sets obj.value = 0, call it on c and print
# d.value.
# Expected output:
# 99 True
# 0
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 9 (Medium)
# Create a class Wallet with owner and balance, methods
# spend(amount) that raises ValueError("Not enough money") if
# amount > balance, and pay(amount, other_wallet) that moves money
# from this wallet to another Wallet object.
# Ana has 50, Bob has 10. Ana pays Bob 20, then Bob tries to spend
# 100 (catch the error).
# Expected output:
# Ana: 30 | Bob: 30
# Error: Not enough money
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 10 (Hard)
# Library system with two classes that interact:
#   Book(title)  with an attribute available = True
#   Member(name) with a list borrowed = []
#     borrow(book): if book.available -> mark it unavailable and
#                   add it to borrowed; else print
#                   "<title> is not available"
#     return_book(book): the opposite
# Ana borrows "Dune", Bob tries to borrow "Dune", Ana returns it,
# Bob borrows it. Print the titles each member has borrowed.
# Expected output:
# Dune is not available
# Ana: []
# Bob: ['Dune']
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 11 (Hard - mini challenge)
# Student grades. Create:
#   Student(name) with a dict grades = {} and methods
#     add_grade(subject, score) - raise ValueError if not 0..100
#     average()                 - 0 if there are no grades
#     __str__ -> "<name>: avg <average with 1 decimal>"
#   Classroom() with a list students and methods
#     add(student), best_student(), class_average()
# Use the data below. Print each student, the best student's name
# and the class average (1 decimal).
data = {
    "Ana": {"math": 90, "art": 85},
    "Bob": {"math": 70, "art": 95, "music": 80},
    "Chen": {"math": 100},
}
# Expected output:
# Ana: avg 87.5
# Bob: avg 81.7
# Chen: avg 100.0
# Best: Chen
# Class average: 89.7
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 12 (Hard - mini challenge)
# Shopping cart with discounts. Create:
#   Product(name, price)
#   Cart() storing {product_name: [product, qty]} with methods
#     add(product, qty=1)   - adds to the quantity if already there
#     remove(name)          - remove the line completely
#     subtotal()
#     total(discount_code=None) - "SAVE10" gives 10% off,
#         "FLAT5" gives 5 off (never below 0); unknown code -> no discount
#     __len__ is NOT needed; write item_count() returning the sum of qty
# Add: 2 x Book(15.0), 3 x Pen(2.5), 1 x Pen again, 1 x Mug(9.0),
# then remove "Mug".
# Expected output:
# Items: 6
# Subtotal: 40.00
# With SAVE10: 36.00
# With FLAT5: 35.00
# With BADCODE: 40.00
# ---------------------------------------------------------------
# Your code here

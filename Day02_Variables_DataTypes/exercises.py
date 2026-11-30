"""
Day 2 - Exercises
Write your code under each "# Your code here".
Run with:  python exercises.py

IMPORTANT: when an exercise says "the user types ...", you can practise
with input(), but to keep this file running without waiting, store the
value in a variable as a STRING, e.g.  age_text = "25"   (that is
exactly what input() would give you).

Levels:  [Easy] 🟢   [Medium] 🟡   [Hard] 🔴
"""

# ------------------------------------------------------------
# Exercise 1 🟢 Easy - About me
# Create variables: name (str), age (int), height_m (float),
# likes_python (bool). Print them in one sentence using an f-string.
#
# Expected output (example):
# I am Sam, 27 years old, 1.8 m tall. Likes Python: True
# ------------------------------------------------------------
print("\n--- Exercise 1 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 2 🟢 Easy - What type is it?
# Print the type of each value: 7, 7.0, "7", True, None
#
# Expected output:
# <class 'int'>
# <class 'float'>
# <class 'str'>
# <class 'bool'>
# <class 'NoneType'>
# ------------------------------------------------------------
print("\n--- Exercise 2 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 3 🟢 Easy - Fix the names
# These names are invalid. Make valid snake_case versions, give each
# the value shown, and print all three on one line.
#   2nd_place = "Ben"      user-name = "ana99"      total price = 45.5
#
# Expected output:
# Ben ana99 45.5
# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 4 🟢 Easy - Convert it
# Start with: a = "12", b = "3.5", c = 8
# Print: a as int + 1, b as float * 2, c as a string joined with "kg"
#
# Expected output:
# 13
# 7.0
# 8kg
# ------------------------------------------------------------
print("\n--- Exercise 4 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 5 🟢 Easy - Swap
# coffee_cup = "tea" and tea_cup = "coffee" are in the wrong cups.
# Swap them in ONE line, then print both.
#
# Expected output:
# coffee_cup: coffee
# tea_cup: tea
# ------------------------------------------------------------
print("\n--- Exercise 5 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 6 🟡 Medium - Truthy or falsy?
# Predict FIRST, then check: print bool() of each value:
# 0, 42, "", "0", " ", None, 0.0, "False"
#
# Expected output:
# False True False True True False False True
# (hint: print them all in one print() call)
# ------------------------------------------------------------
print("\n--- Exercise 6 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 7 🟡 Medium - Age next year (input practice)
# The user types their birth year. input() gives you text.
# Use: birth_year_text = "1998"   (pretend input)
# Calculate the age they will have at the end of 2026.
#
# Expected output:
# You will be 28 years old in 2026.
# ------------------------------------------------------------
print("\n--- Exercise 7 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 8 🟡 Medium - Shopping bill with constants
# Create a constant VAT_RATE = 0.2. The user buys 3 notebooks.
# quantity_text = "3"   and   price_text = "2.50"   (pretend input)
# Print the net total, the VAT, and the total with VAT.
#
# Expected output:
# Net: 7.5
# VAT: 1.5
# Total: 9.0
# ------------------------------------------------------------
print("\n--- Exercise 8 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 9 🟡 Medium - Decimal string to int
# The user typed the weight "72.8" (a string).
# Print it as a float, then as an int (cut off).
# Do NOT use int("72.8") directly - it crashes! Why?
#
# Expected output:
# 72.8
# 72
# ------------------------------------------------------------
print("\n--- Exercise 9 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 10 🟡 Medium - Same object?
# Create x = 1000 and y = x. Print whether id(x) == id(y).
# Then do x = x + 1 and print x, y and whether id(x) == id(y) now.
#
# Expected output:
# True
# 1001 1000
# False
# ------------------------------------------------------------
print("\n--- Exercise 10 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 11 🔴 Hard - Mini-challenge: Seconds converter
# The user typed a number of seconds: seconds_text = "100000"
# Convert it into days, hours, minutes and seconds.
# Hint: // is whole-number division and % is the remainder.
#   100000 // 86400 = 1 day,  100000 % 86400 = 13600 seconds left ...
#
# Expected output:
# 100000 seconds = 1 days, 3 hours, 46 minutes, 40 seconds
# ------------------------------------------------------------
print("\n--- Exercise 11 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 12 🔴 Hard - Mini-challenge: Student report card
# Three test scores were typed by the user as text:
#   math_text = "78", science_text = "91.5", english_text = "84"
# 1) Convert them to numbers.
# 2) Calculate the total and the average.
# 3) Store passed = average >= 60 (a bool).
# 4) Print a report like below, and the type of 'average' and 'passed'.
#
# Expected output:
# --- Report card: Priya ---
# Math: 78.0  Science: 91.5  English: 84.0
# Total: 253.5
# Average: 84.5
# Passed: True
# <class 'float'> <class 'bool'>
# ------------------------------------------------------------
print("\n--- Exercise 12 ---")
# Your code here

"""
Day 15 - Exercises: Modules, Packages and the Standard Library
Write your answer under each "# Your code here".
Run: python exercises.py   (from this folder, so my_utils can be found)
Put your imports inside each exercise for practice (in real code they go at the top).
"""

print("Day 15 exercises - fill in the code below.")

# ---------------------------------------------------------------
# Exercise 1 (Easy)
# Import the math module with "import math" and print the square
# root of 144 and the value of pi rounded to 2 decimals.
# Expected output:
# 12.0
# 3.14
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 2 (Easy)
# Use "from ... import ..." to import ONLY mean and median from the
# statistics module. Print both for the list below.
marks = [70, 85, 90, 55, 85]
# Expected output:
# mean: 77
# median: 85
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 3 (Easy)
# Import the platform module with the alias "pf" and print the
# Python version using pf.python_version().
# Expected output (your version may differ):
# Python 3.14.0
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 4 (Easy)
# From our own package, import slugify and use it on the title below.
title = "My First Blog Post!!"
# Expected output:
# my-first-blog-post
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 5 (Medium)
# Using my_utils.math_tools, print:
#   - the average of 10, 20, 30, 45
#   - the list of prime numbers between 50 and 70 (use is_prime)
# Expected output:
# 26.25
# [53, 59, 61, 67]
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 6 (Medium)
# Use random with seed 7 to simulate rolling one dice 10 times
# (random.randint(1, 6)). Print the rolls and how many were sixes.
# With seed 7 the output is always the same. Expected output:
# rolls: [3, 2, 4, 6, 1, 1, 5, 1, 3, 5]
# sixes: 1
# (Hint: a list comprehension with "for _ in range(10)" and list.count)
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 7 (Medium)
# Use collections.Counter to find the 2 most common words in the text.
text = "red blue red green blue red yellow blue red"
# Expected output:
# [('red', 4), ('blue', 3)]
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 8 (Medium)
# Use collections.defaultdict(list) to group these students by grade.
students = [("Ana", "A"), ("Bob", "B"), ("Chen", "A"), ("Dia", "C"), ("Eli", "B")]
# Expected output:
# {'A': ['Ana', 'Chen'], 'B': ['Bob', 'Eli'], 'C': ['Dia']}
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 9 (Medium)
# Using datetime.date and timedelta: the course started on
# 1 Dec 2026 and lasts 30 days (Day 1 to Day 30).
# Print the date of the last day and its weekday name.
# Expected output:
# 2026-12-30 Wednesday
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 10 (Hard)
# Use os and sys to print:
#   - whether the folder "my_utils" exists next to this script
#     (hint: os.path.dirname(os.path.abspath(__file__)))
#   - how many .py files are inside my_utils
#   - True/False: is the script's folder the FIRST item in sys.path?
# Expected output:
# my_utils exists: True
# .py files in my_utils: 3
# script folder first in sys.path: True
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 11 (Hard - mini challenge)
# Timing: use time.perf_counter() to compare how long it takes to
# compute the sum of squares of 0..999_999 with
#   a) a list comprehension inside sum()
#   b) a generator expression inside sum()
# Print both results are equal, and print each time with 3 decimals.
# Expected output (times will differ):
# Same result: True
# list: 0.051s
# generator: 0.048s
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 12 (Hard - mini challenge)
# Password-ish generator with random + string modules.
# The "string" module has string.ascii_letters and string.digits.
# Use random.seed(1) and random.choice to build 3 codes, each 8
# characters long, made from letters and digits. Put them in a list
# using a list comprehension and print it. Then print whether all
# codes have length 8 (use all()).
# Hint: "".join(random.choice(alphabet) for _ in range(8)) makes one code.
# Expected output (with seed 1 it is always the same 3 codes):
# ['iK2ZWeqh', 'FWCEPyYn', 'gFb51yBM']
# All length 8: True
# (Remember: real passwords should use the "secrets" module!)
# ---------------------------------------------------------------
# Your code here

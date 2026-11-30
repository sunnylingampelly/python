"""
Day 9 - Tuples and Sets: exercises
Write your code under each "# Your code here".
Run often:  python exercises.py
Tip: sets have no order - use sorted(...) when you print them.

Difficulty:  🟢 Easy   🟡 Medium   🔴 Hard
"""

print("Day 9 exercises - tuples and sets")

# ---------------------------------------------------------------
# Exercise 1 🟢 - Unpack a tuple
# Unpack the tuple into 3 variables and print a sentence.
# Expected output:
#   Laptop costs $899.99 (5 in stock)
product = ("Laptop", 899.99, 5)
# Your code here


# ---------------------------------------------------------------
# Exercise 2 🟢 - One-item tuple
# Create a variable `single` that is a tuple containing only the
# string "admin". Print it and its type.
# Expected output:
#   ('admin',)
#   <class 'tuple'>
# Your code here


# ---------------------------------------------------------------
# Exercise 3 🟢 - Unique visitors
# Count how many DIFFERENT users visited, and print them sorted.
# Expected output:
#   Unique visitors: 4
#   ['ana', 'ben', 'cy', 'dee']
visits = ["ana", "ben", "ana", "cy", "ben", "ana", "dee"]
# Your code here


# ---------------------------------------------------------------
# Exercise 4 🟢 - Safe removal
# From the set `banned`, remove "spam" and "scam" (which is NOT in the set)
# without causing an error. Print the result sorted.
# Expected output:
#   ['fake', 'virus']
banned = {"spam", "virus", "fake"}
# Your code here


# ---------------------------------------------------------------
# Exercise 5 🟡 - Swap and rotate
# a) Swap a and b in ONE line.
# b) "Rotate" the three variables x, y, z to the left in ONE line
#    (x gets y's value, y gets z's, z gets x's).
# Expected output:
#   a = 2, b = 1
#   x = 20, y = 30, z = 10
a = 1
b = 2
x = 10
y = 20
z = 30
# Your code here


# ---------------------------------------------------------------
# Exercise 6 🟡 - Friends in common
# Print the friends that both people have, the friends only Ana has,
# and all friends together (all sorted).
# Expected output:
#   Common: ['carl', 'dina']
#   Only Ana: ['bob']
#   All: ['bob', 'carl', 'dina', 'eli', 'fay']
ana_friends = {"bob", "carl", "dina"}
ben_friends = {"carl", "dina", "eli", "fay"}
# Your code here


# ---------------------------------------------------------------
# Exercise 7 🟡 - Job match
# Does the candidate have ALL required skills? Which are missing?
# Which extra skills do they have?
# Expected output:
#   Has all required skills: False
#   Missing: ['docker']
#   Extra: ['excel', 'git']
required = {"python", "sql", "docker"}
candidate = {"python", "sql", "excel", "git"}
# Your code here


# ---------------------------------------------------------------
# Exercise 8 🟡 - Student records (list of tuples)
# Loop over the records (unpack in the for line!) and print students
# with a score >= 80. Then print the name of the top student.
# Expected output:
#   Ana - 91
#   Cy - 85
#   Top student: Ana
records = [("Ana", 91), ("Ben", 72), ("Cy", 85), ("Dee", 64)]
# Your code here


# ---------------------------------------------------------------
# Exercise 9 🟡 - namedtuple
# Create a namedtuple `Book` with fields title, author, year.
# Make a list of the 3 books below, then print the books published
# before 1950, using the field names.
# Expected output:
#   1984 by George Orwell (1949)
#   Brave New World by Aldous Huxley (1932)
# Books:
#   "1984", "George Orwell", 1949
#   "Brave New World", "Aldous Huxley", 1932
#   "Fahrenheit 451", "Ray Bradbury", 1953
# Your code here


# ---------------------------------------------------------------
# Exercise 10 🔴 - Changes between two versions
# Two versions of a list of installed packages. Print:
#   - added packages (in new, not in old)
#   - removed packages (in old, not in new)
#   - everything that changed (in exactly one of them)
# Expected output:
#   Added: ['numpy', 'pandas']
#   Removed: ['flask']
#   Changed: ['flask', 'numpy', 'pandas']
old_packages = ["requests", "flask", "pytest"]
new_packages = ["requests", "pytest", "numpy", "pandas"]
# Your code here


# ---------------------------------------------------------------
# Exercise 11 🔴 Mini-challenge - Grid of visited cells
# A robot starts at (0, 0). Each move changes its position:
#   "U" -> y + 1,  "D" -> y - 1,  "R" -> x + 1,  "L" -> x - 1
# Store every position it visits (including the start) as a TUPLE in
# a SET. Print how many DIFFERENT cells it visited, the final position,
# and whether it ever came back to the start after leaving.
# Expected output:
#   Unique cells: 6
#   Final position: (1, 1)
#   Returned to start: True
moves = "URRDLLUR"
# Your code here


# ---------------------------------------------------------------
# Exercise 12 🔴 Mini-challenge - Pairs that sum to a target
# Find all UNIQUE pairs of numbers in `nums` that add up to `target`.
# Use a set of numbers you have "seen" for speed. Store each pair as a
# sorted tuple in a set so (3, 7) and (7, 3) count once.
# Expected output:
#   Pairs: [(1, 9), (3, 7), (4, 6)]
nums = [3, 7, 1, 9, 4, 6, 7, 3, 5]
target = 10
# Your code here

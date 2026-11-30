"""
Day 8 - Lists: exercises
Write your code under each "# Your code here".
Run often:  python exercises.py
Only open solutions.py after you have really tried!

Difficulty:  🟢 Easy   🟡 Medium   🔴 Hard
(No functions yet - just write the code directly.)
"""

print("Day 8 exercises - lists")

# ---------------------------------------------------------------
# Exercise 1 🟢 - First, last, middle
# Given the list below, print the first item, the last item and
# the middle item (use len() // 2 for the middle index).
# Expected output:
#   First: Mon
#   Last: Sun
#   Middle: Thu
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
# Your code here


# ---------------------------------------------------------------
# Exercise 2 🟢 - Shopping list
# Start with: cart = ["milk", "bread"]
#   - add "eggs" at the end
#   - add "butter" at the beginning
#   - add "tea" and "rice" with ONE method call
#   - remove "bread"
#   - print the final list and its length
# Expected output:
#   ['butter', 'milk', 'eggs', 'tea', 'rice']
#   Items: 5
# Your code here


# ---------------------------------------------------------------
# Exercise 3 🟢 - Statistics
# For the scores below, print the lowest, highest, total and
# average (2 decimals).
# Expected output:
#   Min: 55 | Max: 98 | Total: 459 | Average: 76.50
scores = [72, 88, 55, 98, 61, 85]
# Your code here


# ---------------------------------------------------------------
# Exercise 4 🟢 - Slicing practice
# Using nums = list(range(1, 11)) print:
#   a) the first 3 numbers           -> [1, 2, 3]
#   b) the last 3 numbers            -> [8, 9, 10]
#   c) every second number           -> [1, 3, 5, 7, 9]
#   d) the list reversed             -> [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
# Your code here


# ---------------------------------------------------------------
# Exercise 5 🟡 - Even and odd
# Split the numbers into two NEW lists: evens and odds.
# Expected output:
#   Evens: [12, 4, 8, 20]
#   Odds: [7, 15, 3]
numbers = [12, 7, 4, 15, 8, 3, 20]
# Your code here


# ---------------------------------------------------------------
# Exercise 6 🟡 - Remove duplicates, keep order
# Build a new list without duplicates. Keep the FIRST appearance order.
# (Don't use set() - we learn it tomorrow.)
# Expected output:
#   ['red', 'blue', 'green', 'yellow']
colors = ["red", "blue", "red", "green", "blue", "yellow", "red"]
# Your code here


# ---------------------------------------------------------------
# Exercise 7 🟡 - Top 3 without changing the original
# Print the 3 highest prices (highest first) and prove the original
# list did not change.
# Expected output:
#   Top 3: [99.9, 45.0, 30.5]
#   Original: [12.5, 99.9, 30.5, 8.0, 45.0]
prices = [12.5, 99.9, 30.5, 8.0, 45.0]
# Your code here


# ---------------------------------------------------------------
# Exercise 8 🟡 - The copy bug
# This code has a bug: changing `backup` also changes `team`.
# Fix it so `team` stays the same. Then print both.
# Expected output:
#   team:   [['Ana', 'Ben'], ['Cy', 'Dee']]
#   backup: [['Ana', 'Ben', 'Eve'], ['Cy', 'Dee']]
team = [["Ana", "Ben"], ["Cy", "Dee"]]
backup = team            # <- fix this line (and any import you need)
backup[0].append("Eve")
# Your code here (print team and backup)


# ---------------------------------------------------------------
# Exercise 9 🟡 - Unpacking a record
# Use ONE line of unpacking to get the name, the email and a list
# of all the remaining tags.
# Expected output:
#   Name: Lena
#   Email: lena@mail.com
#   Tags: ['python', 'sql', 'excel']
record = "Lena;lena@mail.com;python;sql;excel"
# Your code here


# ---------------------------------------------------------------
# Exercise 10 🔴 - Matrix stats
# For the matrix below print:
#   - the sum of every row
#   - the sum of every column
#   - the main diagonal (top-left to bottom-right)
# Expected output:
#   Row sums: [6, 15, 24]
#   Column sums: [12, 15, 18]
#   Diagonal: [1, 5, 9]
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
# Your code here


# ---------------------------------------------------------------
# Exercise 11 🔴 Mini-challenge - Second largest
# Find the second largest DIFFERENT value WITHOUT using sort() or sorted().
# Use one loop and two variables (largest, second).
# Expected output:
#   Second largest: 42
values = [17, 42, 8, 99, 42, 99, 3]
# Your code here


# ---------------------------------------------------------------
# Exercise 12 🔴 Mini-challenge - Rotate and chunk
# a) Rotate the list to the right by k positions (use slicing).
#    [1, 2, 3, 4, 5, 6, 7] with k = 3 -> [5, 6, 7, 1, 2, 3, 4]
#    Make it work for any k, even k bigger than the length (hint: %).
# b) Split the list into chunks of size 3 (the last chunk may be smaller).
#    -> [[1, 2, 3], [4, 5, 6], [7]]
# Expected output:
#   Rotated: [5, 6, 7, 1, 2, 3, 4]
#   Rotated by 10: [5, 6, 7, 1, 2, 3, 4]
#   Chunks: [[1, 2, 3], [4, 5, 6], [7]]
data = [1, 2, 3, 4, 5, 6, 7]
k = 3
# Your code here

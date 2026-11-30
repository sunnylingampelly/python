"""
Day 13 - Exercises: Comprehensions and Generators
Write your answer under each "# Your code here".
Run this file often: python exercises.py
Try every exercise BEFORE you open solutions.py.
"""

print("Day 13 exercises - fill in the code below.")

# ---------------------------------------------------------------
# Exercise 1 (Easy)
# Use a list comprehension to make a list of cubes of 1..6.
# Expected output:
# [1, 8, 27, 64, 125, 216]
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 2 (Easy)
# From the list below, keep only the words longer than 4 letters,
# in UPPERCASE.
words = ["sun", "planet", "moon", "galaxy", "star", "comet"]
# Expected output:
# ['PLANET', 'GALAXY', 'COMET']
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 3 (Easy)
# Turn every number into "even" or "odd" (keep the same length).
numbers = [3, 8, 11, 14, 0]
# Expected output:
# ['odd', 'even', 'odd', 'even', 'even']
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 4 (Easy)
# Make a dict that maps each fruit to the number of letters in it.
fruits = ["apple", "fig", "banana"]
# Expected output:
# {'apple': 5, 'fig': 3, 'banana': 6}
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 5 (Medium)
# Use a set comprehension to get the UNIQUE first letters (lowercase)
# of these names. Print them sorted.
names = ["Alice", "bob", "Anna", "Ben", "carl", "Chris"]
# Expected output:
# ['a', 'b', 'c']
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 6 (Medium)
# Stock prices in dollars. Make a NEW dict with only items that cost
# more than 50, and convert the price to euros (multiply by 0.92,
# round to 2 decimals).
stock = {"keyboard": 45.0, "monitor": 199.99, "mouse": 19.5, "chair": 120.0}
# Expected output:
# {'monitor': 183.99, 'chair': 110.4}
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 7 (Medium)
# Flatten this list of lists, keeping only positive numbers.
nested = [[1, -2, 3], [-4, 5], [6, -7, 8, 9]]
# Expected output:
# [1, 3, 5, 6, 8, 9]
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 8 (Medium)
# Transpose this 3x2 matrix using a NESTED comprehension (no zip).
grid = [[1, 2],
        [3, 4],
        [5, 6]]
# Expected output:
# [[1, 3, 5], [2, 4, 6]]
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 9 (Medium)
# Using a generator expression (NOT a list), print:
#  a) the sum of all numbers from 1 to 1000 that divide by 7
#  b) whether ANY word in `tags` starts with "#"
tags = ["python", "#coding", "learn"]
# Expected output:
# 71071
# True
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 10 (Hard)
# Write a generator function countdown(n) that yields n, n-1, ..., 1
# and then yields "Liftoff!".
# Print all values on one line using a for loop and end=" ".
# Expected output:
# 5 4 3 2 1 Liftoff!
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 11 (Hard - mini challenge)
# Write a generator function squares_forever() that yields
# 1, 4, 9, 16, ... with no end. Then use it to build a list of the
# first 8 square numbers that are EVEN.
# Hint: loop over the generator and stop with break when you have 8.
# Expected output:
# [4, 16, 36, 64, 100, 144, 196, 256]
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 12 (Hard - mini challenge)
# Word report. From the sentence below:
#  a) make a list of clean words: lowercase, without "." and ","
#  b) make a dict {word: count} only for words that appear 2+ times
#  c) make big_words = clean * 1000 (the words repeated 1000 times).
#     Using sys.getsizeof, print whether a generator of the word
#     lengths of big_words is smaller than a list of those lengths.
#     (Put "import sys" at the top of your code.)
sentence = "The cat sat. The dog sat, the bird sang. A cat ran."
# Expected output:
# ['the', 'cat', 'sat', 'the', 'dog', 'sat', 'the', 'bird', 'sang', 'a', 'cat', 'ran']
# {'the': 3, 'cat': 2, 'sat': 2}
# Generator smaller: True
# ---------------------------------------------------------------
# Your code here

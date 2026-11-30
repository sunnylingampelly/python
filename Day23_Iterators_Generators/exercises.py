"""
Day 23 - Exercises: Iterators, Generators, itertools, functools
Write your code under each "# Your code here".
This file runs without errors as it is. Run:  python exercises.py
"""

import itertools  # you will need these
import functools


# ------------------------------------------------------------------
# Exercise 1 🟢 Easy - iter() and next()
# Make an iterator from the string "abc" with iter(). Call next() three
# times and print the results on one line. Then call next() with a
# default value "END".
# Expected output:
#   a b c
#   END
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 2 🟢 Easy - Simple generator
# Write a generator function evens(limit) that yields the even numbers
# from 0 up to (and including) limit.
#   print(list(evens(10)))
# Expected output:
#   [0, 2, 4, 6, 8, 10]
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 3 🟢 Easy - Generator expression
# Using ONE generator expression inside sum(), compute the sum of the
# lengths of all words in: words = ["python", "is", "really", "fun"]
# Expected output:
#   17
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 4 🟡 Medium - Iterator class
# Write an iterator class Steps(start, stop, step) that works like
# range() but also supports float steps. Use __iter__ and __next__.
#   print(list(Steps(0, 1, 0.25)))
#   print(list(Steps(10, 20, 5)))
# Expected output:
#   [0, 0.25, 0.5, 0.75]
#   [10, 15]
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 5 🟡 Medium - Infinite generator + islice
# Write an infinite generator squares() that yields 1, 4, 9, 16, ...
# Use itertools.islice to print the first 6 values, and
# itertools.takewhile to print all squares below 50.
# Expected output:
#   [1, 4, 9, 16, 25, 36]
#   [1, 4, 9, 16, 25, 36, 49]
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 6 🟡 Medium - Generator pipeline
# Given:
#   lines = ["10", "abc", "25", "", "-4", "7", "x1", "100"]
# Build a pipeline of 3 generators:
#   1. only_numbers(lines) -> yields int(line) for lines that are valid
#      integers (use try/except ValueError)
#   2. only_positive(nums) -> yields numbers > 0
#   3. doubled(nums) -> yields n * 2
# Print list(...) of the final pipeline.
# Expected output:
#   [20, 50, 14, 200]
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 7 🟡 Medium - yield from
# Write a recursive generator walk(tree) that yields all names in a
# nested dict tree (depth-first, key first, then its children):
#   tree = {"root": {"docs": {"a.txt": {}, "b.txt": {}}, "img": {"c.png": {}}}}
#   print(list(walk(tree)))
# Expected output:
#   ['root', 'docs', 'a.txt', 'b.txt', 'img', 'c.png']
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 8 🟡 Medium - groupby
# Group these words by their first letter (sort first!) and print a
# dict {letter: [words]}.
#   words = ["banana", "apple", "cherry", "avocado", "blueberry", "apricot"]
# Expected output:
#   {'a': ['apple', 'apricot', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 9 🟡 Medium - Combinatorics
# a) How many different 3-letter "codes" can you make from "ABCD" if
#    order matters and letters cannot repeat? (permutations) -> print the count
# b) How many different teams of 2 from ["Ana", "Bo", "Cy", "Di"]?
#    (combinations) -> print the teams joined with "&"
# c) All dice pairs (1-6, 1-6) that sum to 10 (product)
# Expected output:
#   24
#   ['Ana&Bo', 'Ana&Cy', 'Ana&Di', 'Bo&Cy', 'Bo&Di', 'Cy&Di']
#   [(4, 6), (5, 5), (6, 4)]
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 10 🟡 Medium - functools
# a) Use functools.reduce to find the product of [2, 3, 4, 5].
# b) Use functools.partial to create `celsius_to_f` from
#    def convert(value, factor, offset): return value * factor + offset
#    with factor=1.8 and offset=32. Print celsius_to_f(100).
# c) Use accumulate to show the running total of [5, 10, -3, 8].
# Expected output:
#   120
#   212.0
#   [5, 15, 12, 20]
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 11 🔴 Hard - lru_cache: count paths in a grid
# You are in the top-left corner of a grid with `rows` x `cols` cells
# and can only move RIGHT or DOWN. Write a recursive function
# paths(rows, cols) that counts the ways to reach the bottom-right.
# (paths(1, c) = 1, paths(r, 1) = 1, otherwise paths(r-1, c) + paths(r, c-1))
# Decorate it with @functools.lru_cache so paths(18, 18) is instant.
#   print(paths(3, 3)); print(paths(18, 18))
# Expected output:
#   6
#   2333606220
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 12 🔴 Hard - Mini challenge: sales report with generators
# Raw CSV-like lines (imagine a huge file):
#   raw = [
#       "date,region,amount",
#       "2026-12-01,North,120.50",
#       "2026-12-01,South,80.00",
#       "2026-12-02,North,not_a_number",
#       "2026-12-02,East,200.00",
#       "2026-12-03,South,40.25",
#       "2026-12-03,North,99.50",
#   ]
# 1. Write a generator parse(lines) that skips the header and yields
#    dicts {"date":..., "region":..., "amount": float}, skipping bad rows.
# 2. Using itertools.groupby (sorted by region), print each region with
#    its total, formatted with 2 decimals.
# 3. Using itertools.accumulate, print the running total of all amounts
#    in the original order, rounded to 2 decimals.
# Expected output:
#   East: 200.00
#   North: 220.00
#   South: 120.25
#   [120.5, 200.5, 400.5, 440.75, 540.25]
# ------------------------------------------------------------------
# Your code here


print("exercises.py ran without errors.")

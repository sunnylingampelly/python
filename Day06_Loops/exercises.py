"""
Day 6 - Exercises
Write your code under each "# Your code here".
Run with:  python exercises.py

Be careful with while loops: if your program hangs, press Ctrl+C.

Levels:  [Easy] 🟢   [Medium] 🟡   [Hard] 🔴
"""

# ------------------------------------------------------------
# Exercise 1 🟢 Easy - Count down
# Use range() with a negative step to print 10 down to 1 on one line,
# then "Happy New Year!".
#
# Expected output:
# 10 9 8 7 6 5 4 3 2 1 Happy New Year!
# ------------------------------------------------------------
print("\n--- Exercise 1 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 2 🟢 Easy - Sum 1 to 100
# Use a for loop and an accumulator to add up all numbers 1..100.
#
# Expected output:
# Sum of 1..100 = 5050
# ------------------------------------------------------------
print("\n--- Exercise 2 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 3 🟢 Easy - Shopping list with numbers
# items = ["bread", "milk", "eggs", "apples"]
# Print a numbered list starting at 1 using enumerate().
#
# Expected output:
# 1. bread
# 2. milk
# 3. eggs
# 4. apples
# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 4 🟢 Easy - Count the vowels
# sentence = "Loops make repetitive work easy"
# Count the vowels (a, e, i, o, u - ignore case).
#
# Expected output:
# Vowels: 12
# ------------------------------------------------------------
print("\n--- Exercise 4 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 5 🟡 Medium - FizzBuzz (classic interview question)
# For numbers 1 to 15: print "Fizz" if divisible by 3, "Buzz" if
# divisible by 5, "FizzBuzz" if divisible by both, else the number.
# Print them on one line separated by spaces.
#
# Expected output:
# 1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz
# ------------------------------------------------------------
print("\n--- Exercise 5 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 6 🟡 Medium - Student results with zip
# students = ["Ana", "Ben", "Chen", "Dev"]
# marks = [72, 45, 88, 59]
# Print each student with PASS (>= 50) or FAIL, then the class
# average (1 decimal) and how many passed.
#
# Expected output:
# Ana   72 PASS
# Ben   45 FAIL
# Chen  88 PASS
# Dev   59 PASS
# Average: 66.0 | Passed: 3/4
# ------------------------------------------------------------
print("\n--- Exercise 6 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 7 🟡 Medium - Doubling money (while)
# You invest 1000 at 7% interest per year. How many years until you
# have at least 2000? Print the years and the final amount.
#
# Expected output:
# After 11 years you have 2104.85
# ------------------------------------------------------------
print("\n--- Exercise 7 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 8 🟡 Medium - First negative (break + else)
# Search each list for the first negative number. Use break and the
# loop's else for "no negatives".
#   readings_a = [12, 7, -3, 8, -1]
#   readings_b = [5, 9, 14]
#
# Expected output:
# First negative: -3 at position 2
# No negative readings
# ------------------------------------------------------------
print("\n--- Exercise 8 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 9 🟡 Medium - Pyramid of numbers
# Print this pattern for height = 5 (nested loops or string tricks).
#
# Expected output:
#     1
#    121
#   12321
#  1234321
# 123454321
# ------------------------------------------------------------
print("\n--- Exercise 9 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 10 🟡 Medium - Skip the bad data (continue)
# prices_text = ["4.50", "n/a", "12.00", "", "3.25", "free"]
# Add up only the values that are valid numbers (a valid value has
# digits and at most one "." - hint: text.replace(".", "", 1).isdigit()).
# Count how many values were skipped.
#
# Expected output:
# Total: 19.75 (skipped 3 values)
# ------------------------------------------------------------
print("\n--- Exercise 10 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 11 🔴 Hard - Mini-challenge: Prime numbers
# Print all prime numbers between 2 and 50 on one line, then how many
# there are. Use nested loops and the loop else ("no divisor found").
# Bonus: only test divisors up to the square root (d * d <= n).
#
# Expected output:
# 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
# Found 15 primes
# ------------------------------------------------------------
print("\n--- Exercise 11 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 12 🔴 Hard - Mini-challenge: Number guessing game (simulated)
# The secret number is 37. The player has at most 6 tries.
# Instead of input(), take guesses one by one from:
#   guesses = [50, 25, 37, 40]
# For each guess print "Too high", "Too low" or "Correct! ...".
# Stop when the guess is correct (break) or the tries run out.
# If the player never guessed it, print "Game over..." (loop else).
#
# Expected output:
# Try 1: 50 -> Too high
# Try 2: 25 -> Too low
# Try 3: 37 -> Correct! You needed 3 tries.
# ------------------------------------------------------------
print("\n--- Exercise 12 ---")
# Your code here

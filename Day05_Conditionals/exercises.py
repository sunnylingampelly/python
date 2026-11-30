"""
Day 5 - Exercises
Write your code under each "# Your code here".
Run with:  python exercises.py

Values that would come from input() are given as variables so the
file runs without waiting. Change them to test different branches!

Levels:  [Easy] 🟢   [Medium] 🟡   [Hard] 🔴
"""

# ------------------------------------------------------------
# Exercise 1 🟢 Easy - Positive, negative or zero
# number = -4. Print whether it is positive, negative or zero.
#
# Expected output:
# -4 is negative
# ------------------------------------------------------------
print("\n--- Exercise 1 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 2 🟢 Easy - Free delivery
# cart_total = 42.5. Delivery is free from 50 upwards, otherwise 4.99.
# Print how much more the customer must spend for free delivery,
# or "Free delivery!" if they already qualify.
#
# Expected output:
# Spend 7.50 more for free delivery
# ------------------------------------------------------------
print("\n--- Exercise 2 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 3 🟢 Easy - Ternary: pass or fail
# exam_score = 58, pass mark = 60. Use ONE ternary expression to set
# result to "PASS" or "FAIL", then print it.
#
# Expected output:
# Result: FAIL
# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 4 🟢 Easy - Empty name check (truthy/falsy)
# user_name = "   " (only spaces). If the name is empty after strip(),
# print "Please enter a name", otherwise "Hi, <name>".
# Use `if not ...` - don't compare with "".
#
# Expected output:
# Please enter a name
# ------------------------------------------------------------
print("\n--- Exercise 4 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 5 🟡 Medium - Grade calculator
# score = 73. Print the letter grade:
#   90-100 A, 80-89 B, 70-79 C, 60-69 D, below 60 F
#   If the score is below 0 or above 100, print "Invalid score".
#
# Expected output:
# 73 -> C
# ------------------------------------------------------------
print("\n--- Exercise 5 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 6 🟡 Medium - Cinema ticket price
# age = 67, is_student = False, day = "Tue"
# Rules:  children under 12: 6.00
#         65 and over: 7.00
#         students: 8.00
#         everyone else: 11.00
#         On "Tue" every ticket is 2.00 cheaper.
#
# Expected output:
# Ticket price: 5.00
# ------------------------------------------------------------
print("\n--- Exercise 6 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 7 🟡 Medium - Leap year with if/elif/else
# year = 1900. Print whether it is a leap year using if/elif/else:
#   divisible by 400 -> leap
#   divisible by 100 -> not leap
#   divisible by 4   -> leap
#   otherwise        -> not leap
#
# Expected output:
# 1900 is not a leap year
# ------------------------------------------------------------
print("\n--- Exercise 7 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 8 🟡 Medium - Days in a month (match)
# month = "feb", year = 2028. Use match with | patterns to print
# how many days the month has (Feb: 29 in a leap year, else 28).
# Unknown month -> "Unknown month".
#
# Expected output:
# feb 2028 has 29 days
# ------------------------------------------------------------
print("\n--- Exercise 8 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 9 🟡 Medium - Fix the bugs
# The code below has 3 logic bugs (it runs, but gives wrong answers).
# Copy it, fix it, and test with fruit = "kiwi" and quantity = 10.
#
#   if fruit == "apple" or "banana":
#       print("We sell this fruit")
#   if quantity > 10:
#       print("Bulk discount")
#   elif quantity > 0:
#       print("Normal price")
#   elif quantity > 50:
#       print("Wholesale")
#
# Rules: we sell apple and banana; 10 or more = bulk discount;
#        more than 50 = wholesale (check it FIRST).
#
# Expected output:
# We don't sell kiwi
# Bulk discount
# ------------------------------------------------------------
print("\n--- Exercise 9 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 10 🟡 Medium - Simple calculator (match)
# a = 12, b = 5, op = "/"
# Use match on op for "+", "-", "*", "/". For "/" use a guard to
# refuse division by zero. Unknown operators -> "Unknown operator".
#
# Expected output:
# 12 / 5 = 2.4
# ------------------------------------------------------------
print("\n--- Exercise 10 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 11 🔴 Hard - Mini-challenge: BMI advisor
# weight_kg = 82, height_m = 1.78
# BMI = weight / height ** 2  (show it with 1 decimal)
# Category:  below 18.5 Underweight, below 25 Normal,
#            below 30 Overweight, otherwise Obese
# Also: if the category is not Normal, print an extra line
# "Tip: talk to a doctor about a healthy plan."
#
# Expected output:
# BMI: 25.9
# Category: Overweight
# Tip: talk to a doctor about a healthy plan.
# ------------------------------------------------------------
print("\n--- Exercise 11 ---")
# Your code here


# ------------------------------------------------------------
# Exercise 12 🔴 Hard - Mini-challenge: Text adventure command parser
# command = "  TAKE   Golden Key "
# Normalise it (strip, lower, split into words) and use match:
#   ["look"]                 -> "You see a dark room."
#   ["go", direction]        -> only "north"/"south"/"east"/"west" are valid
#                               (use a guard) -> "You go <direction>."
#   ["go", _]                -> "You can't go that way."
#   ["take", *words]         -> "You take the <words joined by space>."
#                               (*words captures ALL remaining words)
#   ["quit" | "exit"]        -> "Goodbye!"
#   anything else            -> "Unknown command."
# Test with the command above. Then change the command to "go up",
# "Go North" and "look" and run again (tomorrow you'll learn loops to
# test many commands at once).
#
# Expected output:
# You take the golden key.
# (with "go up":    You can't go that way.)
# (with "Go North": You go north.)
# (with "look":     You see a dark room.)
# ------------------------------------------------------------
print("\n--- Exercise 12 ---")
# Your code here

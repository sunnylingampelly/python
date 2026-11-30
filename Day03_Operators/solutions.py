"""
Day 3 - Solutions
"""
import math

# ------------------------------------------------------------
print("\n--- Exercise 1 ---")
slices = 23
friends = 4
print("Each friend:", slices // friends)   # whole slices per friend
print("Left over:", slices % friends)      # the remainder

# ------------------------------------------------------------
print("\n--- Exercise 2 ---")
number = 37
print(f"Is {number} even?", number % 2 == 0)     # even = remainder 0 when / 2
print("Divisible by 3?", number % 3 == 0)

# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
# 4 ** 2 first (16), then 3 * 16 (48), then 2 + 48 = 50
# (20 - 5) // 4 = 15 // 4 = 3
# -2 ** 2 = -(2 ** 2) = -4
# 10 / 4 * 2 = 2.5 * 2 = 5.0 (left to right)
print(2 + 3 * 4 ** 2, (20 - 5) // 4, -2 ** 2, 10 / 4 * 2)

# ------------------------------------------------------------
print("\n--- Exercise 4 ---")
balance = 500
balance += 250
print(balance)
balance -= 120
print(balance)
balance *= 1.10                # +10% interest = multiply by 1.10
print(round(balance, 2))       # round hides the tiny float error

# ------------------------------------------------------------
print("\n--- Exercise 5 ---")
temperature = 31
print("Nice weather:", 15 <= temperature <= 30)

# ------------------------------------------------------------
print("\n--- Exercise 6 ---")
age = 16
has_ticket = True
with_parent = True
# Brackets make the two rules easy to read.
can_watch = (age >= 18 and has_ticket) or (with_parent and age >= 15)
print("Can watch:", can_watch)

# ------------------------------------------------------------
print("\n--- Exercise 7 ---")
# `or` returns the first truthy value; "" is falsy.
nickname = ""
print("Hello,", nickname or "Anonymous")
nickname = "Ace"
print("Hello,", nickname or "Anonymous")

# ------------------------------------------------------------
print("\n--- Exercise 8 ---")
total = 0.10 + 0.20 + 0.30
print(total, total == 0.6)
print(round(total, 2))
print(math.isclose(total, 0.6))

# ------------------------------------------------------------
print("\n--- Exercise 9 ---")
number = 4729
n = number
# % 10 gives the last digit, // 10 removes it. Repeat 4 times.
# (On Day 6 you'll do this with a loop for any number of digits.)
digit_sum = 0
digit_sum += n % 10    # 9
n //= 10               # 472
digit_sum += n % 10    # 2
n //= 10               # 47
digit_sum += n % 10    # 7
n //= 10               # 4
digit_sum += n % 10    # 4
print(f"Sum of digits of {number} = {digit_sum}")

# ------------------------------------------------------------
print("\n--- Exercise 10 ---")
radius = 0.75
area = math.pi * radius ** 2
print("Table area:", round(area, 2), "m2")

people = 47
seats_per_table = 6
print("Tables needed:", math.ceil(people / seats_per_table))  # 7.83 -> 8

# ------------------------------------------------------------
print("\n--- Exercise 11 ---")
food = 86.40
TIP_RATE = 0.125
people = 3

tip = food * TIP_RATE
total = food + tip
share = total / people
# Multiply by 100 to work in cents, round UP, then go back to euros.
share_rounded_up = math.ceil(round(share * 100, 6)) / 100
# (the inner round(..., 6) removes tiny float noise like 3240.0000000004)

print("Tip:", round(tip, 2))
print("Total:", round(total, 2))
print("Each pays:", share_rounded_up)

# ------------------------------------------------------------
print("\n--- Exercise 12 ---")
# Same expression for each year. On Day 6 you'll use a loop instead
# of repeating it.
year = 2024
print(year, (year % 4 == 0 and year % 100 != 0) or year % 400 == 0)
year = 1900
print(year, (year % 4 == 0 and year % 100 != 0) or year % 400 == 0)
year = 2000
print(year, (year % 4 == 0 and year % 100 != 0) or year % 400 == 0)
year = 2026
print(year, (year % 4 == 0 and year % 100 != 0) or year % 400 == 0)

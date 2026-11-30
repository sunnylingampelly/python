"""
Day 3 - Operators and Expressions
Examples for every concept in notes.md.

Run it:   python examples.py
"""
import math
from decimal import Decimal

# ============================================================
print("\n=== 1. Arithmetic operators ===")
# ============================================================
a, b = 7, 2
print("a + b  =", a + b)
print("a - b  =", a - b)
print("a * b  =", a * b)
print("a / b  =", a / b)      # true division -> float
print("a // b =", a // b)     # floor division
print("a % b  =", a % b)      # remainder
print("a ** b =", a ** b)     # power
print("-a     =", -a)


# ============================================================
print("\n=== 2. / always gives a float ===")
# ============================================================
print("10 / 2 =", 10 / 2)
print("type:", type(10 / 2))


# ============================================================
print("\n=== 3. // floor division ===")
# ============================================================
sweets = 17
children = 5
print("Each child gets:", sweets // children)
print("17.0 // 5 =", 17.0 // 5)
print("-17 // 5 =", -17 // 5, "(rounds DOWN, towards minus infinity)")


# ============================================================
print("\n=== 4. % modulo (remainder) ===")
# ============================================================
print("Sweets left over:", sweets % children)
print("14 is even?", 14 % 2 == 0)
print("15 is even?", 15 % 2 == 0)
print("Last digit of 1234:", 1234 % 10)
print("1234 without last digit:", 1234 // 10)
print("25 divisible by 5?", 25 % 5 == 0)

total_minutes = 135
hours = total_minutes // 60
minutes = total_minutes % 60
print(f"{total_minutes} minutes = {hours}h {minutes}min")


# ============================================================
print("\n=== 5. ** power ===")
# ============================================================
print("2 ** 3 =", 2 ** 3)
print("10 ** 6 =", 10 ** 6)
print("9 ** 0.5 =", 9 ** 0.5, "(square root)")
print("2 ** -1 =", 2 ** -1)


# ============================================================
print("\n=== 6. Operators with strings, and mixing int/float ===")
# ============================================================
print('"ab" + "cd" =', "ab" + "cd")
print('"ha" * 3 =', "ha" * 3)
print("-" * 20)
print("3 + 2.0 =", 3 + 2.0)
print("4 * 2.5 =", 4 * 2.5)


# ============================================================
print("\n=== 7. Precedence ===")
# ============================================================
print("2 + 3 * 4   =", 2 + 3 * 4)
print("(2 + 3) * 4 =", (2 + 3) * 4)
print("10 - 4 - 3  =", 10 - 4 - 3)
print("2 ** 3 ** 2 =", 2 ** 3 ** 2, "(right to left)")
print("-3 ** 2     =", -3 ** 2)
print("(-3) ** 2   =", (-3) ** 2)
print("100 / 10 * 2 =", 100 / 10 * 2)

s1, s2, s3 = 80, 90, 70
print("Wrong average:", s1 + s2 + s3 / 3)
print("Right average:", (s1 + s2 + s3) / 3)


# ============================================================
print("\n=== 8. Assignment operators ===")
# ============================================================
balance = 100
balance += 50
print("after += 50:", balance)
balance -= 30
print("after -= 30:", balance)
balance *= 2
print("after *= 2:", balance)
balance /= 4
print("after /= 4:", balance)
balance //= 7
print("after //= 7:", balance)
balance %= 3
print("after %= 3:", balance)
power = 3
power **= 2
print("3 **= 2:", power)

message = "Hello"
message += " World"
print(message)

count = 0
count += 1          # Python has no count++
print("count:", count)

print("Walrus:", (total := 5 + 5), "and total is", total)


# ============================================================
print("\n=== 9. Comparison operators ===")
# ============================================================
age = 17
print("age >= 18:", age >= 18)
print("age == 17:", age == 17)
print("age != 17:", age != 17)
print("age < 18:", age < 18)
print("3 == 3.0:", 3 == 3.0)
print('"5" == 5:', "5" == 5)

temperature = 22
print("Comfortable (18-25)?", 18 <= temperature <= 25)


# ============================================================
print("\n=== 10. Comparing strings ===")
# ============================================================
print('"apple" < "banana":', "apple" < "banana")
print('"Zebra" < "apple":', "Zebra" < "apple")
print('"apple" == "Apple":', "apple" == "Apple")
print('ord("A"), ord("a"):', ord("A"), ord("a"))


# ============================================================
print("\n=== 11. Logical operators ===")
# ============================================================
person_age = 25
has_ticket = True
print("Can enter concert:", person_age >= 18 and has_ticket)

is_weekend = False
is_holiday = True
print("Day off:", is_weekend or is_holiday)

is_raining = False
print("Go for a walk:", not is_raining)

print("Truth table for and / or:")
print("True and False =", True and False)
print("True or False  =", True or False)
print("not True       =", not True)


# ============================================================
print("\n=== 12. Short-circuit evaluation ===")
# ============================================================
x = 0
# 10 / x would crash, but it never runs because x != 0 is False:
print("x != 0 and 10 / x > 1 ->", x != 0 and 10 / x > 1)
# 10 / 0 never runs because the left side is already True:
print("True or 10 / 0 ->", True or 10 / 0)


# ============================================================
print("\n=== 13. and / or return a value ===")
# ============================================================
print('"" or "Guest"   ->', "" or "Guest")
print('"Ana" or "Guest" ->', "Ana" or "Guest")
print("0 and 5 ->", 0 and 5)
print("3 and 5 ->", 3 and 5)
user_name = ""
display_name = user_name or "Guest"
print("Welcome,", display_name)


# ============================================================
print("\n=== 14. Identity: is / is not ===")
# ============================================================
list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a
print("list_a == list_b:", list_a == list_b)   # same values
print("list_a is list_b:", list_a is list_b)   # different objects
print("list_a is list_c:", list_a is list_c)   # same object
result = None
print("result is None:", result is None)
print("result is not None:", result is not None)


# ============================================================
print("\n=== 15. Membership: in / not in ===")
# ============================================================
print('"a" in "banana":', "a" in "banana")
print('"cat" in "concatenate":', "cat" in "concatenate")
print('"z" not in "banana":', "z" not in "banana")
fruits = ["apple", "mango", "kiwi"]
print('"mango" in fruits:', "mango" in fruits)
print('"grape" in fruits:', "grape" in fruits)
email = "ana@example.com"
print("Looks like an e-mail:", "@" in email and "." in email)


# ============================================================
print("\n=== 16. The float gotcha: 0.1 + 0.2 ===")
# ============================================================
print("0.1 + 0.2 =", 0.1 + 0.2)
print("0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3)
print("round(0.1 + 0.2, 2) =", round(0.1 + 0.2, 2))
print("math.isclose(0.1 + 0.2, 0.3):", math.isclose(0.1 + 0.2, 0.3))
price_cents = 10 + 20                      # money as whole cents
print("Using cents:", price_cents / 100)
print('Decimal("0.1") + Decimal("0.2") =', Decimal("0.1") + Decimal("0.2"))


# ============================================================
print("\n=== 17. round() ===")
# ============================================================
print("round(3.14159, 2) =", round(3.14159, 2))
print("round(3.7) =", round(3.7))
print("round(1234.5, -2) =", round(1234.5, -2))
print("Banker's rounding:")
print("  round(0.5) =", round(0.5))
print("  round(1.5) =", round(1.5))
print("  round(2.5) =", round(2.5))
print("  round(3.5) =", round(3.5))


# ============================================================
print("\n=== 18. abs(), divmod(), min(), max(), pow() ===")
# ============================================================
print("abs(-7) =", abs(-7))
print("abs(-2.5) =", abs(-2.5))
print("Temperature difference:", abs(12 - 19))
print("divmod(17, 5) =", divmod(17, 5))
h, m = divmod(135, 60)
print(f"135 min -> {h}h {m}min")
print("min(4, 9, 1) =", min(4, 9, 1))
print("max(4, 9, 1) =", max(4, 9, 1))
print("pow(2, 10) =", pow(2, 10))
print("pow(2, 10, 1000) =", pow(2, 10, 1000))


# ============================================================
print("\n=== 19. The math module ===")
# ============================================================
print("math.pi =", math.pi)
print("math.e =", math.e)
print("math.sqrt(16) =", math.sqrt(16))
print("math.floor(3.7) =", math.floor(3.7))
print("math.ceil(3.2) =", math.ceil(3.2))
print("math.trunc(-3.7) =", math.trunc(-3.7))
print("math.pow(2, 3) =", math.pow(2, 3))
print("math.factorial(5) =", math.factorial(5))
print("math.gcd(12, 18) =", math.gcd(12, 18))
print("math.hypot(3, 4) =", math.hypot(3, 4))
print("math.inf > 10**100:", math.inf > 10 ** 100)


# ============================================================
print("\n=== 20. Real examples ===")
# ============================================================
# How many boxes do I need?
items = 53
box_size = 10
print("Boxes needed for 53 items:", math.ceil(items / box_size))

# Pizza area
diameter = 30
radius = diameter / 2
area = math.pi * radius ** 2
print("Area of a 30 cm pizza:", round(area, 1), "cm2")

# Shopping bill with discount
unit_price = 2.40
quantity = 5
discount_percent = 10
subtotal = unit_price * quantity
discount = subtotal * discount_percent / 100
to_pay = subtotal - discount
print("Subtotal:", round(subtotal, 2))
print("Discount:", round(discount, 2))
print("To pay:", round(to_pay, 2))

from math import sqrt, pi
print("from math import sqrt, pi ->", sqrt(25), pi)

print("\nEnd of Day 3 examples.")

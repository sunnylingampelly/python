"""
Day 2 - Variables and Data Types
Examples for every concept in notes.md.

Run it:   python examples.py
(No typing needed: where input() would be used, we use a fixed value.)
"""

# ============================================================
print("\n=== 1. Creating variables ===")
# ============================================================
name = "Maria"
age = 28
print(name)
print(age)
print(name, "is", age, "years old")


# ============================================================
print("\n=== 2. Changing a variable ===")
# ============================================================
score = 10
print("Start:", score)
score = 15
print("After new value:", score)
score = score + 5            # take the old value, add 5, store it back
print("After + 5:", score)


# ============================================================
print("\n=== 3. Variables make code clear ===")
# ============================================================
price = 4.99
quantity = 3
total = price * quantity
print("Price:", price)
print("Quantity:", quantity)
print("Total:", total)


# ============================================================
print("\n=== 4. Naming rules and conventions ===")
# ============================================================
first_name = "Ana"           # snake_case: good
student2 = "Ben"             # digits are OK (not at the start)
_hidden = "secret"           # can start with underscore
Age = 99                     # different from 'age' (case-sensitive!)
print(first_name, student2, _hidden)
print("age =", age, "| Age =", Age)
# Invalid names (would be SyntaxError):
# 2student = "x"
# first-name = "x"
# first name = "x"
# class = "x"

import keyword
print("Number of Python keywords:", len(keyword.kwlist))
print("Some keywords:", keyword.kwlist[:8])


# ============================================================
print("\n=== 5. int - whole numbers ===")
# ============================================================
students = 32
temperature = -4
population = 8_000_000_000   # underscores only help humans read
print(students, temperature, population)
print("2 ** 100 =", 2 ** 100)   # Python ints have no size limit


# ============================================================
print("\n=== 6. float - decimal numbers ===")
# ============================================================
item_price = 19.99
height = 1.75
distance = 1.5e3             # 1.5 x 10^3
print(item_price, height, distance)
print("10 / 2 =", 10 / 2)    # division always gives a float


# ============================================================
print("\n=== 7. str - text ===")
# ============================================================
city = "Tokyo"
letter = 'A'
empty = ""
message = "I'm learning Python"
print(city, letter, message)
print("Empty string between bars: |" + empty + "|")
print('"25" + "5" =', "25" + "5")   # joins text
print("25 + 5 =", 25 + 5)           # adds numbers


# ============================================================
print("\n=== 8. bool - True / False ===")
# ============================================================
is_logged_in = True
has_discount = False
print("Logged in?", is_logged_in)
print("Discount?", has_discount)
print("10 > 3 ->", 10 > 3)
print("10 < 3 ->", 10 < 3)


# ============================================================
print("\n=== 9. None - no value ===")
# ============================================================
middle_name = None
print("Middle name:", middle_name)


# ============================================================
print("\n=== 10. type() and isinstance() ===")
# ============================================================
print(type(42))
print(type(3.14))
print(type("hi"))
print(type(True))
print(type(None))
print(type("42"), "<- quotes make it a string")
print("isinstance(age, int):", isinstance(age, int))
print("isinstance(age, str):", isinstance(age, str))


# ============================================================
print("\n=== 11. Dynamic typing ===")
# ============================================================
x = 10
print(x, type(x))
x = "ten"
print(x, type(x))
x = 10.0
print(x, type(x))
# Strong typing: Python will NOT mix str and int for you:
# print("Age: " + 30)   -> TypeError
height_cm: int = 175     # an optional type hint (not checked at run time)
print("Type hint example:", height_cm)


# ============================================================
print("\n=== 12. Type conversion: int() ===")
# ============================================================
print('int("42") + 8 =', int("42") + 8)
print("int(9.99) =", int(9.99), "(cut off, not rounded)")
print("int(-9.99) =", int(-9.99))
print('int(" 7 ") =', int(" 7 "))
print("int(True) =", int(True))
print('int(float("3.5")) =', int(float("3.5")))
# These would crash with ValueError:
# int("3.5")
# int("hello")
# int("")


# ============================================================
print("\n=== 13. Type conversion: float() and str() ===")
# ============================================================
print('float("19.99") =', float("19.99"))
print("float(5) =", float(5))
print('float("1e3") =', float("1e3"))
years = 30
print("I am " + str(years) + " years old")   # str() lets us join text
print("str(2.5) gives", repr(str(2.5)), "- a string")


# ============================================================
print("\n=== 14. Type conversion: bool() (truthy / falsy) ===")
# ============================================================
print("bool(0)       ->", bool(0))
print("bool(0.0)     ->", bool(0.0))
print('bool("")      ->', bool(""))
print("bool(None)    ->", bool(None))
print("bool(5)       ->", bool(5))
print("bool(-1)      ->", bool(-1))
print('bool("hello") ->', bool("hello"))
print('bool(" ")     ->', bool(" "), "(a space is not empty)")
print('bool("False") ->', bool("False"), "(non-empty text!)")


# ============================================================
print("\n=== 15. Implicit conversion ===")
# ============================================================
print("3 + 2.5 =", 3 + 2.5)       # int + float -> float
print("True + 1 =", True + 1)     # True counts as 1


# ============================================================
print("\n=== 16. f-strings (preview) ===")
# ============================================================
person = "Lena"
person_age = 22
print(f"My name is {person} and I am {person_age} years old.")
print(f"Next year I will be {person_age + 1}.")


# ============================================================
print("\n=== 17. input() always returns a string ===")
# ============================================================
# Real program:   user_name = input("What is your name? ")
user_name = "Omar"                       # pretend the user typed Omar
print(f"Hello, {user_name}!")

# Real program:   age_text = input("Age? ")
age_text = "25"                          # input() gives TEXT, like this
print("type of age_text:", type(age_text))
# print(age_text + 1)   -> TypeError!
age_number = int(age_text)               # convert first
print("Next year you will be", age_number + 1)


# ============================================================
print("\n=== 18. Real example: tip calculator ===")
# ============================================================
# Real program:
# bill = float(input("Bill amount: "))
# tip_percent = int(input("Tip %: "))
bill = float("60")          # pretend the user typed 60
tip_percent = int("15")     # pretend the user typed 15
tip = bill * tip_percent / 100
print(f"Bill: {bill}")
print(f"Tip ({tip_percent}%): {tip}")
print(f"Total: {bill + tip}")


# ============================================================
print("\n=== 19. Multiple assignment ===")
# ============================================================
a, b, c = 1, 2, 3
print(a, b, c)
fruit, kilos, shop = "apples", 2.5, "Market"
print(fruit, kilos, shop)
wins = losses = draws = 0
print("wins, losses, draws:", wins, losses, draws)
# a, b = 1, 2, 3   -> ValueError: too many values to unpack


# ============================================================
print("\n=== 20. Swapping ===")
# ============================================================
left = "coffee"
right = "tea"
print("Before:", left, right)
left, right = right, left
print("After: ", left, right)


# ============================================================
print("\n=== 21. Constants (UPPER_CASE convention) ===")
# ============================================================
VAT_RATE = 0.20
DAYS_IN_WEEK = 7
MAX_LOGIN_ATTEMPTS = 3
net_price = 50
print("Price with VAT:", net_price * (1 + VAT_RATE))
print("Hours in a week:", DAYS_IN_WEEK * 24)
print("Max login attempts:", MAX_LOGIN_ATTEMPTS)


# ============================================================
print("\n=== 22. id() - same object or not? ===")
# ============================================================
n1 = 500
n2 = n1                       # n2 is a second label on the same object
print("same object?", id(n1) == id(n2))
old_id = id(n1)
n1 = n1 + 1                   # ints are immutable -> a NEW object
print("n1 is now", n1, "| n2 is still", n2)
print("n1 moved to a new object?", id(n1) != old_id)


# ============================================================
print("\n=== 23. Immutable string example ===")
# ============================================================
s1 = "hi"
s2 = s1
s1 = s1 + "!"                 # creates a new string; s2 is unchanged
print("s1:", s1)
print("s2:", s2)


# ============================================================
print("\n=== 24. Mutable preview (lists, Day 8) ===")
# ============================================================
cart = ["apple"]
same_cart = cart              # NOT a copy - same object
cart.append("bread")          # change the object itself
print("cart:", cart)
print("same_cart:", same_cart, "<- also changed!")
print("same object?", cart is same_cart)

print("\nEnd of Day 2 examples.")

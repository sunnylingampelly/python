"""
Day 5 - Solutions
"""

# ------------------------------------------------------------
print("\n--- Exercise 1 ---")
number = -4
if number > 0:
    print(f"{number} is positive")
elif number < 0:
    print(f"{number} is negative")
else:
    print(f"{number} is zero")

# ------------------------------------------------------------
print("\n--- Exercise 2 ---")
FREE_DELIVERY_FROM = 50
cart_total = 42.5
if cart_total >= FREE_DELIVERY_FROM:
    print("Free delivery!")
else:
    missing = FREE_DELIVERY_FROM - cart_total
    print(f"Spend {missing:.2f} more for free delivery")

# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
PASS_MARK = 60
exam_score = 58
result = "PASS" if exam_score >= PASS_MARK else "FAIL"
print("Result:", result)

# ------------------------------------------------------------
print("\n--- Exercise 4 ---")
user_name = "   "
user_name = user_name.strip()      # "   " becomes "" (falsy)
if not user_name:
    print("Please enter a name")
else:
    print(f"Hi, {user_name}")

# ------------------------------------------------------------
print("\n--- Exercise 5 ---")
score = 73
# Check invalid values first, then from the highest grade down.
if score < 0 or score > 100:
    print("Invalid score")
elif score >= 90:
    print(f"{score} -> A")
elif score >= 80:
    print(f"{score} -> B")
elif score >= 70:
    print(f"{score} -> C")
elif score >= 60:
    print(f"{score} -> D")
else:
    print(f"{score} -> F")

# ------------------------------------------------------------
print("\n--- Exercise 6 ---")
age = 67
is_student = False
day = "Tue"

# Step 1: the base price (order matters: age rules first).
if age < 12:
    price = 6.00
elif age >= 65:
    price = 7.00
elif is_student:
    price = 8.00
else:
    price = 11.00

# Step 2: a separate `if` because the discount applies ON TOP.
if day == "Tue":
    price -= 2.00

print(f"Ticket price: {price:.2f}")

# ------------------------------------------------------------
print("\n--- Exercise 7 ---")
year = 1900
# Most specific rule (400) first, then 100, then 4.
if year % 400 == 0:
    print(f"{year} is a leap year")
elif year % 100 == 0:
    print(f"{year} is not a leap year")
elif year % 4 == 0:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

# ------------------------------------------------------------
print("\n--- Exercise 8 ---")
month = "feb"
year = 2028
is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

match month:
    case "jan" | "mar" | "may" | "jul" | "aug" | "oct" | "dec":
        print(f"{month} {year} has 31 days")
    case "apr" | "jun" | "sep" | "nov":
        print(f"{month} {year} has 30 days")
    case "feb":
        days = 29 if is_leap else 28
        print(f"{month} {year} has {days} days")
    case _:
        print("Unknown month")

# ------------------------------------------------------------
print("\n--- Exercise 9 ---")
fruit = "kiwi"
quantity = 10
# Bug 1: `fruit == "apple" or "banana"` is always True.
if fruit in ("apple", "banana"):
    print("We sell this fruit")
else:
    print(f"We don't sell {fruit}")
# Bug 2: > 50 must be checked FIRST, otherwise it is never reached.
# Bug 3: "10 or more" means >= 10, not > 10.
if quantity > 50:
    print("Wholesale")
elif quantity >= 10:
    print("Bulk discount")
elif quantity > 0:
    print("Normal price")

# ------------------------------------------------------------
print("\n--- Exercise 10 ---")
a = 12
b = 5
op = "/"
match op:
    case "+":
        print(f"{a} + {b} = {a + b}")
    case "-":
        print(f"{a} - {b} = {a - b}")
    case "*":
        print(f"{a} * {b} = {a * b}")
    case "/" if b == 0:                 # guard: checked before the next case
        print("Error: cannot divide by zero")
    case "/":
        print(f"{a} / {b} = {a / b}")
    case _:
        print("Unknown operator")

# ------------------------------------------------------------
print("\n--- Exercise 11 ---")
weight_kg = 82
height_m = 1.78
bmi = weight_kg / height_m ** 2        # ** happens before /

if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

print(f"BMI: {bmi:.1f}")
print(f"Category: {category}")
if category != "Normal":
    print("Tip: talk to a doctor about a healthy plan.")

# ------------------------------------------------------------
print("\n--- Exercise 12 ---")
command = "  TAKE   Golden Key "
words = command.strip().lower().split()    # ['take', 'golden', 'key']

match words:
    case ["look"]:
        print("You see a dark room.")
    case ["go", direction] if direction in ("north", "south", "east", "west"):
        print(f"You go {direction}.")
    case ["go", _]:
        print("You can't go that way.")
    case ["take", *item_words]:            # *item_words = all the other words
        print(f"You take the {' '.join(item_words)}.")
    case ["quit" | "exit"]:
        print("Goodbye!")
    case _:
        print("Unknown command.")

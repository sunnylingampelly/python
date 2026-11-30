"""
Day 5 - Conditionals: if / elif / else and match
Examples for every concept in notes.md.

Run it:   python examples.py
Change the values at the top of each section and run again to see
other branches.
"""

# ============================================================
print("\n=== 1. Simple if ===")
# ============================================================
temperature = 31
if temperature > 30:
    print("It's hot! Drink water.")
print("Have a nice day")

temperature = 18
if temperature > 30:
    print("It's hot! Drink water.")    # skipped this time
print("(18 degrees: the if block was skipped)")


# ============================================================
print("\n=== 2. A block with several lines ===")
# ============================================================
balance = 500
withdraw = 200
if withdraw <= balance:
    balance -= withdraw
    print("Please take your cash")
    print(f"New balance: {balance}")


# ============================================================
print("\n=== 3. if / else ===")
# ============================================================
age = 15
if age >= 18:
    print("You can vote")
else:
    print("Too young to vote")

number = 7
if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")


# ============================================================
print("\n=== 4. if / elif / else: grades ===")
# ============================================================
score = 84
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
print(f"Score {score} -> grade {grade}")


# ============================================================
print("\n=== 5. elif without else ===")
# ============================================================
traffic_light = "yellow"
if traffic_light == "green":
    print("Go")
elif traffic_light == "yellow":
    print("Slow down")
elif traffic_light == "red":
    print("Stop")


# ============================================================
print("\n=== 6. Separate ifs vs elif ===")
# ============================================================
score = 95
print("Separate ifs:")
if score >= 90:
    print("  A")
if score >= 80:
    print("  B   <- also printed, a bug!")
print("elif chain:")
if score >= 90:
    print("  A")
elif score >= 80:
    print("  B")


# ============================================================
print("\n=== 7. Nested if ===")
# ============================================================
has_account = True
password_ok = False
if has_account:
    if password_ok:
        print("Welcome back!")
    else:
        print("Wrong password")
else:
    print("Please sign up")

# Flattening with `and`
driver_age = 25
has_licence = True
if driver_age >= 18 and has_licence:
    print("You can rent a car")


# ============================================================
print("\n=== 8. Truthy and falsy ===")
# ============================================================
name = ""
if name:
    print(f"Hello, {name}")
else:
    print("Name is empty!")

cart_items = 3
if cart_items:
    print("Go to checkout")

print("Falsy check of several values:")
print("  bool(0) =", bool(0), "| bool('') =", bool(""), "| bool(None) =", bool(None))
print("  bool([]) =", bool([]), "| bool('0') =", bool("0"), "| bool(' ') =", bool(" "))

discount = None
if discount is None:
    print("Discount not set")
discount = 0
if discount is not None:
    print(f"Discount is set to {discount} (0 is a real value!)")


# ============================================================
print("\n=== 9. Combining conditions ===")
# ============================================================
applicant_age = 30
income = 2500
has_debt = False
if applicant_age >= 21 and income >= 2000 and not has_debt:
    print("Loan approved")
else:
    print("Loan rejected")

day = "Sunday"
if day == "Saturday" or day == "Sunday":
    print("Weekend! (using or)")
if day in ("Saturday", "Sunday"):
    print("Weekend! (using in)")

hour = 14
if 9 <= hour < 17:
    print("The shop is open")

is_member = False
total = 120
has_coupon = True
if (is_member or has_coupon) and total > 100:
    print("You get 10% off")


# ============================================================
print("\n=== 10. Ternary expression ===")
# ============================================================
age = 20
status = "adult" if age >= 18 else "minor"
print(status)

items = 1
print(f"You have {items} {'item' if items == 1 else 'items'}")
items = 4
print(f"You have {items} {'item' if items == 1 else 'items'}")

total = 45
delivery = 0 if total >= 50 else 4.99
print(f"Delivery: {delivery}")

a, b = 8, 13
bigger = a if a > b else b
print("Bigger number:", bigger)


# ============================================================
print("\n=== 11. match with literal values ===")
# ============================================================
command = "stop"
match command:
    case "start":
        print("Starting engine")
    case "stop":
        print("Stopping engine")
    case "pause":
        print("Pausing")
    case _:
        print("Unknown command")


# ============================================================
print("\n=== 12. match with | (several values) ===")
# ============================================================
day = "Sat"
match day:
    case "Mon" | "Tue" | "Wed" | "Thu" | "Fri":
        print("Work day")
    case "Sat" | "Sun":
        print("Weekend")
    case _:
        print("Not a day")


# ============================================================
print("\n=== 13. match with a capture pattern ===")
# ============================================================
http_status = 418
match http_status:
    case 200:
        print("OK")
    case 404:
        print("Not found")
    case other:
        print(f"Unhandled status: {other}")


# ============================================================
print("\n=== 14. match with guards ===")
# ============================================================
temperature = 23
match temperature:
    case t if t < 0:
        print("Freezing")
    case t if t < 15:
        print("Cold")
    case t if t < 25:
        print("Pleasant")
    case _:
        print("Hot")


# ============================================================
print("\n=== 15. match on types, with as ===")
# ============================================================
value = 3.5
match value:
    case int() | float() as number if number < 0:
        print("Negative number")
    case int():
        print("An integer")
    case float():
        print("A float")
    case str():
        print("Some text")

value = -7
match value:
    case int() | float() as number if number < 0:
        print(f"Negative number: {number}")
    case _:
        print("Something else")


# ============================================================
print("\n=== 16. match on a sequence (preview) ===")
# ============================================================
user_input = "go north"
match user_input.split():
    case ["go", direction]:
        print(f"You walk {direction}")
    case ["take", item]:
        print(f"You pick up the {item}")
    case ["quit"]:
        print("Bye!")
    case _:
        print("I don't understand")

user_input = "take lamp"
match user_input.split():
    case ["go", direction]:
        print(f"You walk {direction}")
    case ["take", item]:
        print(f"You pick up the {item}")
    case _:
        print("I don't understand")


# ============================================================
print("\n=== 17. pass ===")
# ============================================================
score = 50
if score > 100:
    pass            # TODO: bonus points later
else:
    print("Normal score")


# ============================================================
print("\n=== 18. Real example: shipping cost ===")
# ============================================================
country = "UK"
weight_kg = 2.5
is_premium = False

if is_premium:
    cost = 0
elif country == "UK":
    cost = 3.99 if weight_kg <= 2 else 6.99
elif country in ("FR", "DE", "ES"):
    cost = 9.99
else:
    cost = 19.99
print(f"Shipping to {country}: {cost:.2f}")


# ============================================================
print("\n=== 19. Real example: login check with input() ===")
# ============================================================
# Real program:
#   username = input("Username: ")
#   password = input("Password: ")
username = "  Admin "            # pretend the user typed this
password = "secret123"
CORRECT_USER = "admin"
CORRECT_PASSWORD = "secret123"

username = username.strip().lower()     # normalise before comparing
if not username or not password:
    print("Please fill in both fields")
elif username == CORRECT_USER and password == CORRECT_PASSWORD:
    print(f"Welcome, {username}!")
else:
    print("Wrong username or password")


# ============================================================
print("\n=== 20. Common bugs (and the fix) ===")
# ============================================================
color = "blue"
# The "or" trap: always True because "green" is truthy
if color == "red" or "green":
    print("Bug: says warm colour for blue!")
# Fixed:
if color in ("red", "green"):
    print("Warm colour")
else:
    print("Fixed: blue is not a warm colour")

# Wrong elif order
score = 95
if score >= 60:
    wrong_grade = "D"
elif score >= 90:
    wrong_grade = "A"
print("Wrong order gives:", wrong_grade)
if score >= 90:
    right_grade = "A"
elif score >= 60:
    right_grade = "D"
print("Right order gives:", right_grade)

print("\nEnd of Day 5 examples.")

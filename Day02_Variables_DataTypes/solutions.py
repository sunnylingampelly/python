"""
Day 2 - Solutions
Pretend-input values are stored as strings, exactly like input() returns.
"""

# ------------------------------------------------------------
print("\n--- Exercise 1 ---")
name = "Sam"
age = 27
height_m = 1.8
likes_python = True
print(f"I am {name}, {age} years old, {height_m} m tall. Likes Python: {likes_python}")

# ------------------------------------------------------------
print("\n--- Exercise 2 ---")
print(type(7))
print(type(7.0))
print(type("7"))
print(type(True))
print(type(None))

# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
# Names can't start with a digit, can't contain '-' or spaces.
second_place = "Ben"
user_name = "ana99"
total_price = 45.5
print(second_place, user_name, total_price)

# ------------------------------------------------------------
print("\n--- Exercise 4 ---")
a = "12"
b = "3.5"
c = 8
print(int(a) + 1)       # "12" -> 12, then + 1
print(float(b) * 2)     # "3.5" -> 3.5, then * 2
print(str(c) + "kg")    # 8 -> "8", then join text

# ------------------------------------------------------------
print("\n--- Exercise 5 ---")
coffee_cup = "tea"
tea_cup = "coffee"
coffee_cup, tea_cup = tea_cup, coffee_cup   # swap in one line
print("coffee_cup:", coffee_cup)
print("tea_cup:", tea_cup)

# ------------------------------------------------------------
print("\n--- Exercise 6 ---")
# Falsy: 0, "", None, 0.0. Every non-empty string is truthy ("0", " ", "False").
print(bool(0), bool(42), bool(""), bool("0"), bool(" "),
      bool(None), bool(0.0), bool("False"))

# ------------------------------------------------------------
print("\n--- Exercise 7 ---")
# Real program: birth_year_text = input("Birth year? ")
birth_year_text = "1998"
CURRENT_YEAR = 2026
birth_year = int(birth_year_text)          # text -> number
age_in_2026 = CURRENT_YEAR - birth_year
print(f"You will be {age_in_2026} years old in {CURRENT_YEAR}.")

# ------------------------------------------------------------
print("\n--- Exercise 8 ---")
VAT_RATE = 0.2
# Real program: quantity_text = input("Quantity? "), price_text = input("Price? ")
quantity_text = "3"
price_text = "2.50"
quantity = int(quantity_text)
unit_price = float(price_text)
net = quantity * unit_price
vat = net * VAT_RATE
print("Net:", net)
print("VAT:", vat)
print("Total:", net + vat)

# ------------------------------------------------------------
print("\n--- Exercise 9 ---")
# int("72.8") crashes because int() only accepts whole-number text.
# So we go text -> float -> int.
weight_text = "72.8"
weight = float(weight_text)
print(weight)
print(int(weight))

# ------------------------------------------------------------
print("\n--- Exercise 10 ---")
x = 1000
y = x                      # y is another label on the SAME object
print(id(x) == id(y))
x = x + 1                  # ints are immutable: x now points to a NEW object
print(x, y)
print(id(x) == id(y))

# ------------------------------------------------------------
print("\n--- Exercise 11 ---")
SECONDS_PER_DAY = 24 * 60 * 60     # 86400
SECONDS_PER_HOUR = 60 * 60         # 3600
SECONDS_PER_MINUTE = 60

seconds_text = "100000"
total_seconds = int(seconds_text)

days = total_seconds // SECONDS_PER_DAY
rest = total_seconds % SECONDS_PER_DAY        # seconds left after the days
hours = rest // SECONDS_PER_HOUR
rest = rest % SECONDS_PER_HOUR                # seconds left after the hours
minutes = rest // SECONDS_PER_MINUTE
seconds = rest % SECONDS_PER_MINUTE

print(f"{total_seconds} seconds = {days} days, {hours} hours, "
      f"{minutes} minutes, {seconds} seconds")

# ------------------------------------------------------------
print("\n--- Exercise 12 ---")
student = "Priya"
PASS_MARK = 60
math_text, science_text, english_text = "78", "91.5", "84"

# float() works for both "78" and "91.5"
math_score = float(math_text)
science_score = float(science_text)
english_score = float(english_text)

total = math_score + science_score + english_score
average = total / 3
passed = average >= PASS_MARK      # a comparison gives a bool

print(f"--- Report card: {student} ---")
print(f"Math: {math_score}  Science: {science_score}  English: {english_score}")
print(f"Total: {total}")
print(f"Average: {average}")
print(f"Passed: {passed}")
print(type(average), type(passed))

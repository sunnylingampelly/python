"""
Day 7 - Project 2: Menu-Driven Calculator
=========================================
Reference solution. Try to build your own version FIRST!

Concepts used (all from Week 1):
- import math
- while True menu loop, break, continue
- match / case
- input validation with str methods (no try/except yet)
- f-strings, a simple list for history (append, enumerate)

Run it:  python project2_calculator.py
"""

import math

history = []    # we only use .append() and a for loop - lists come tomorrow!

print("=== Python Calculator ===")

while True:
    print("\n----------- MENU -----------")
    print("1. Add          2. Subtract")
    print("3. Multiply     4. Divide")
    print("5. Power        6. Remainder")
    print("7. Square root")
    print("0. Quit")
    choice = input("Choose an option: ").strip()

    if choice == "0":
        break

    if choice not in ("1", "2", "3", "4", "5", "6", "7"):
        print("Invalid choice. Please type a number from the menu.")
        continue

    # ---- Read the first number ----
    text_a = input("First number: ").strip()
    # Allow one minus sign and one dot, e.g. "-3.5"
    check_a = text_a.replace("-", "", 1).replace(".", "", 1)
    if not check_a.isdigit():
        print(f"'{text_a}' is not a valid number.")
        continue
    a = float(text_a)

    # ---- Read the second number (not needed for square root) ----
    b = 0.0
    if choice != "7":
        text_b = input("Second number: ").strip()
        check_b = text_b.replace("-", "", 1).replace(".", "", 1)
        if not check_b.isdigit():
            print(f"'{text_b}' is not a valid number.")
            continue
        b = float(text_b)

    # ---- Calculate ----
    line = ""   # the text we will show and save in history
    match choice:
        case "1":
            line = f"{a} + {b} = {a + b}"
        case "2":
            line = f"{a} - {b} = {a - b}"
        case "3":
            line = f"{a} * {b} = {a * b}"
        case "4":
            if b == 0:
                print("Error: you cannot divide by zero.")
                continue
            line = f"{a} / {b} = {round(a / b, 6)}"
        case "5":
            if abs(b) > 1000:
                print("Error: exponent too big (max 1000).")
                continue
            if a == 0 and b < 0:
                print("Error: 0 cannot be raised to a negative power.")
                continue
            line = f"{a} ** {b} = {a ** b}"
        case "6":
            if b == 0:
                print("Error: remainder by zero is not allowed.")
                continue
            line = f"{a} % {b} = {a % b}"
        case "7":
            if a < 0:
                print("Error: no real square root of a negative number.")
                continue
            line = f"sqrt({a}) = {round(math.sqrt(a), 6)}"

    print("Result:", line)
    history.append(line)

# ---- Goodbye + history ----
print("\n=== Calculation history ===")
if len(history) == 0:
    print("(no calculations)")
else:
    for number, item in enumerate(history, start=1):
        print(f"{number}. {item}")
print("Goodbye!")

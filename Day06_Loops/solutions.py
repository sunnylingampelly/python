"""
Day 6 - Solutions
"""

# ------------------------------------------------------------
print("\n--- Exercise 1 ---")
for n in range(10, 0, -1):      # stop 0 is not included, so we end at 1
    print(n, end=" ")
print("Happy New Year!")

# ------------------------------------------------------------
print("\n--- Exercise 2 ---")
total = 0                       # accumulator starts BEFORE the loop
for n in range(1, 101):         # 101 so that 100 is included
    total += n
print(f"Sum of 1..100 = {total}")

# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
items = ["bread", "milk", "eggs", "apples"]
for number, item in enumerate(items, start=1):
    print(f"{number}. {item}")

# ------------------------------------------------------------
print("\n--- Exercise 4 ---")
sentence = "Loops make repetitive work easy"
vowels = 0                      # counter
for ch in sentence.lower():
    if ch in "aeiou":
        vowels += 1
print("Vowels:", vowels)

# ------------------------------------------------------------
print("\n--- Exercise 5 ---")
for n in range(1, 16):
    # Check "both" (15) FIRST, otherwise Fizz or Buzz would catch it.
    if n % 15 == 0:
        word = "FizzBuzz"
    elif n % 3 == 0:
        word = "Fizz"
    elif n % 5 == 0:
        word = "Buzz"
    else:
        word = str(n)
    print(word, end=" ")
print()

# ------------------------------------------------------------
print("\n--- Exercise 6 ---")
PASS_MARK = 50
students = ["Ana", "Ben", "Chen", "Dev"]
marks = [72, 45, 88, 59]
total = 0
passed = 0
for name, mark in zip(students, marks):
    result = "PASS" if mark >= PASS_MARK else "FAIL"
    print(f"{name:<5} {mark} {result}")
    total += mark
    if mark >= PASS_MARK:
        passed += 1
average = total / len(marks)
print(f"Average: {average:.1f} | Passed: {passed}/{len(students)}")

# ------------------------------------------------------------
print("\n--- Exercise 7 ---")
amount = 1000
RATE = 0.07
years = 0
while amount < 2000:            # we don't know how many years -> while
    amount *= 1 + RATE
    years += 1
print(f"After {years} years you have {amount:.2f}")

# ------------------------------------------------------------
print("\n--- Exercise 8 ---")
readings_a = [12, 7, -3, 8, -1]
for position, value in enumerate(readings_a):
    if value < 0:
        print(f"First negative: {value} at position {position}")
        break                   # stop at the FIRST one
else:
    print("No negative readings")

readings_b = [5, 9, 14]
for position, value in enumerate(readings_b):
    if value < 0:
        print(f"First negative: {value} at position {position}")
        break
else:                           # runs only because no break happened
    print("No negative readings")

# ------------------------------------------------------------
print("\n--- Exercise 9 ---")
height = 5
for row in range(1, height + 1):
    line = " " * (height - row)          # leading spaces
    for n in range(1, row + 1):          # going up: 1 2 ... row
        line += str(n)
    for n in range(row - 1, 0, -1):      # going down: row-1 ... 1
        line += str(n)
    print(line)

# ------------------------------------------------------------
print("\n--- Exercise 10 ---")
prices_text = ["4.50", "n/a", "12.00", "", "3.25", "free"]
total = 0
skipped = 0
for text in prices_text:
    # Remove ONE dot; what is left must be only digits ("" is not).
    if not text.replace(".", "", 1).isdigit():
        skipped += 1
        continue                # skip to the next value
    total += float(text)
print(f"Total: {total:.2f} (skipped {skipped} values)")

# ------------------------------------------------------------
print("\n--- Exercise 11 ---")
prime_count = 0
for n in range(2, 51):
    d = 2
    while d * d <= n:           # only test up to the square root
        if n % d == 0:
            break               # found a divisor -> not prime
        d += 1
    else:                       # no break -> no divisor -> prime
        print(n, end=" ")
        prime_count += 1
print()
print(f"Found {prime_count} primes")

# ------------------------------------------------------------
print("\n--- Exercise 12 ---")
SECRET = 37
MAX_TRIES = 6
guesses = [50, 25, 37, 40]      # in a real game: int(input("Guess: "))

for attempt, guess in enumerate(guesses[:MAX_TRIES], start=1):
    if guess > SECRET:
        print(f"Try {attempt}: {guess} -> Too high")
    elif guess < SECRET:
        print(f"Try {attempt}: {guess} -> Too low")
    else:
        print(f"Try {attempt}: {guess} -> Correct! You needed {attempt} tries.")
        break
else:
    print(f"Game over... the number was {SECRET}")

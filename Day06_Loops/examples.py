"""
Day 6 - Loops: for, while, range, break, continue
Examples for every concept in notes.md.

Run it:   python examples.py
(No typing needed: where input() would be used, we use fixed values.)
"""

# ============================================================
print("\n=== 1. for over a string ===")
# ============================================================
for letter in "Hi!":
    print(letter)


# ============================================================
print("\n=== 2. for over a list ===")
# ============================================================
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")


# ============================================================
print("\n=== 3. Code after the loop runs once ===")
# ============================================================
for n in [1, 2, 3]:
    print(n)
print("Done!")


# ============================================================
print("\n=== 4. range() ===")
# ============================================================
print("range(5):         ", end="")
for i in range(5):
    print(i, end=" ")
print()

print("range(1, 6):      ", end="")
for i in range(1, 6):
    print(i, end=" ")
print()

print("range(0, 20, 5):  ", end="")
for i in range(0, 20, 5):
    print(i, end=" ")
print()

print("range(10, 0, -2): ", end="")
for i in range(10, 0, -2):
    print(i, end=" ")
print()

for i in range(5, 0, -1):
    print(i, end=" ")
print("Lift off!")

print("list(range(1, 6)) =", list(range(1, 6)))
print("len(range(1, 6)) =", len(range(1, 6)))

for _ in range(3):
    print("Hip hip hooray!")


# ============================================================
print("\n=== 5. Multiplication table ===")
# ============================================================
number = 7
for i in range(1, 11):
    print(f"{number} x {i:>2} = {number * i:>3}")


# ============================================================
print("\n=== 6. while loop ===")
# ============================================================
count = 1
while count <= 3:
    print(f"Count is {count}")
    count += 1              # change the variable, or the loop never ends!
print("Finished")


# ============================================================
print("\n=== 7. while: savings goal ===")
# ============================================================
savings = 0
month = 0
while savings < 1000:
    savings += 150
    month += 1
print(f"Goal reached after {month} months: {savings}")


# ============================================================
print("\n=== 8. while: sum of digits ===")
# ============================================================
n = 4729
digit_sum = 0
while n > 0:
    digit_sum += n % 10     # last digit
    n //= 10                # remove last digit
print("Sum of digits of 4729:", digit_sum)


# ============================================================
print("\n=== 9. while with input() (simulated) ===")
# ============================================================
# Real program:
#   password = input("Password: ")
#   while password != "python123":
#       print("Wrong, try again")
#       password = input("Password: ")
# Here we pretend the user types these, one after another:
typed = ["hello", "Python123", "python123"]
attempt = 0
password = typed[attempt]
while password != "python123":
    print(f"'{password}' is wrong, try again")
    attempt += 1
    password = typed[attempt]
print("Access granted")


# ============================================================
print("\n=== 10. break ===")
# ============================================================
for number in [3, 8, 12, 5, 20]:
    if number > 10:
        print(f"Found a number over 10: {number}")
        break
    print(f"{number} is small")


# ============================================================
print("\n=== 11. continue ===")
# ============================================================
for number in range(1, 8):
    if number % 2 == 0:
        continue            # skip even numbers
    print(number, end=" ")
print()

scores = ["85", "abc", "92", "", "78"]
total = 0
for text in scores:
    if not text.isdigit():
        print(f"Skipping invalid value: {text!r}")
        continue
    total += int(text)
print("Total:", total)


# ============================================================
print("\n=== 12. else on loops (= 'no break') ===")
# ============================================================
numbers = [4, 9, 15, 22]
for n in numbers:
    if n < 0:
        print("Found a negative number")
        break
else:
    print("No negative numbers")

for n in [29, 33]:
    for divisor in range(2, n):
        if n % divisor == 0:
            print(f"{n} is not prime (divisible by {divisor})")
            break
    else:
        print(f"{n} is prime")

attempts = 0
while attempts < 3:
    attempts += 1          # pretend every login failed
else:
    print("Account locked after", attempts, "attempts")


# ============================================================
print("\n=== 13. Nested loops ===")
# ============================================================
for row in range(1, 4):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()

print("Multiplication grid:")
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i * j:4}", end="")
    print()

print("break leaves only the inner loop:")
for i in range(1, 4):
    for j in range(1, 4):
        if j == 2:
            break
        print(f"i={i}, j={j}")


# ============================================================
print("\n=== 14. Pattern printing ===")
# ============================================================
size = 4
print("Right triangle:")
for row in range(1, size + 1):
    print("*" * row)

print("Right triangle with nested loops:")
for row in range(1, size + 1):
    for _ in range(row):
        print("*", end="")
    print()

print("Pyramid:")
for row in range(1, size + 1):
    spaces = " " * (size - row)
    stars = "*" * (2 * row - 1)
    print(spaces + stars)

print("Number triangle:")
for row in range(1, 5):
    for n in range(1, row + 1):
        print(n, end=" ")
    print()

print("Hollow square:")
for row in range(size):
    if row == 0 or row == size - 1:
        print("* " * size)
    else:
        print("* " + "  " * (size - 2) + "* ")


# ============================================================
print("\n=== 15. enumerate() ===")
# ============================================================
names = ["Ana", "Ben", "Chen"]
print("The clumsy way:")
for i in range(len(names)):
    print(i, names[i])
print("With enumerate:")
for i, name in enumerate(names):
    print(i, name)
print("Starting at 1:")
for position, name in enumerate(names, start=1):
    print(f"{position}. {name}")


# ============================================================
print("\n=== 16. zip() ===")
# ============================================================
products = ["Milk", "Bread", "Eggs"]
prices = [1.20, 2.50, 3.10]
for product, price in zip(products, prices):
    print(f"{product:<6} {price:.2f}")

print("zip stops at the shortest:")
for a, b in zip([1, 2, 3, 4], ["x", "y"]):
    print(a, b)

print("enumerate + zip:")
for rank, (name, score) in enumerate(zip(["Ana", "Ben"], [95, 88]), start=1):
    print(rank, name, score)


# ============================================================
print("\n=== 17. Accumulator: total ===")
# ============================================================
cart = [12.99, 5.49, 3.00, 20.00]
total = 0
for price in cart:
    total += price
print(f"Total: {total:.2f}")
print(f"Same with sum(): {sum(cart):.2f}")


# ============================================================
print("\n=== 18. Counter ===")
# ============================================================
exam_scores = [45, 78, 90, 52, 66, 38]
passed = 0
for score in exam_scores:
    if score >= 50:
        passed += 1
print(f"{passed} of {len(exam_scores)} students passed")

vowels = 0
for ch in "Programming in Python":
    if ch.lower() in "aeiou":
        vowels += 1
print("Vowels:", vowels)


# ============================================================
print("\n=== 19. Building a string, finding the max, building a list ===")
# ============================================================
word = "python"
result = ""
for letter in word:
    result = letter + result
print("Reversed:", result)

temperatures = [18, 24, 21, 30, 27]
highest = temperatures[0]
for t in temperatures:
    if t > highest:
        highest = t
print("Highest:", highest, "| max():", max(temperatures))

squares = []
for n in range(1, 6):
    squares.append(n ** 2)
print("Squares:", squares)

grades = [7.5, 8.0, 6.5, 9.0]
grade_total = 0
for g in grades:
    grade_total += g
print(f"Average: {grade_total / len(grades):.2f}")


# ============================================================
print("\n=== 20. Avoiding infinite loops ===")
# ============================================================
# BUG (don't run!):
#   count = 1
#   while count <= 5:
#       print(count)        # forgot count += 1 -> runs forever (Ctrl+C to stop)

x = 0
while x < 10:              # '<' is safe; 'x != 10' would never stop (0,3,6,9,12...)
    x += 3
print("x stopped at", x)

# while True + break, with a safety limit
MAX_TRIES = 3
tries = 0
while True:
    tries += 1
    guess = 4 + tries      # pretend the user guessed 5, 6, 7...
    if guess == 7:
        print(f"Correct after {tries} tries!")
        break
    if tries >= MAX_TRIES:
        print("Out of tries")
        break


# ============================================================
print("\n=== 21. A menu loop (simulated input) ===")
# ============================================================
# Real program:
#   while True:
#       choice = input("Command (add/list/quit): ")
#       ...
commands = ["add", "list", "quit", "never reached"]
step = 0
while True:
    choice = commands[step]
    step += 1
    if choice == "quit":
        print("Bye!")
        break
    print(f"You chose {choice}")


# ============================================================
print("\n=== 22. Walrus operator in a while loop ===")
# ============================================================
# Real program:
#   while (line := input("Item (empty to stop): ")) != "":
#       print(f"Added {line}")
fake_inputs = ["tea", "milk", ""]
index = 0
while (line := fake_inputs[index]) != "":
    print(f"Added {line}")
    index += 1
print("Stopped at the empty line")

print("\nEnd of Day 6 examples. Week 1 almost done!")

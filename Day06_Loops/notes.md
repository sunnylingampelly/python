# Day 6 — Loops: `for`, `while`, `range`, `break`, `continue`

**Date:** Sunday 6 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Repeat code with `for` loops over strings, lists and `range()`
- Use `range(start, stop, step)` correctly
- Repeat code with `while` loops while a condition is true
- Control loops with `break` and `continue`
- Understand the surprising `else` on loops
- Write **nested loops** and print patterns
- Use `enumerate()` and `zip()`
- Use the **accumulator** and **counter** patterns
- Avoid (and escape) **infinite loops**

---

## 1. Why loops?

Imagine printing "Happy birthday" 100 times, or adding up 1,000 prices. Copying a line
1,000 times is crazy. A **loop** repeats a block of code for you.

> **Analogy:** A loop is like a **washing machine programme**: "rinse, spin" — repeat until
> the clothes are clean, or repeat exactly 3 times.

Python has two loops:

| Loop | Use it when... | Example |
|---|---|---|
| `for` | you know **what** to go through (each item, or N times) | each student in a class |
| `while` | you repeat **until a condition** changes | until the user types "quit" |

Each run of the loop body is called an **iteration**.

---

## 2. The `for` loop

### 2.1 Looping over a string

```python
for letter in "Hi!":
    print(letter)
# Output:
# H
# i
# !
```

Read it as: "**for each** letter **in** the string, do the indented block".
`letter` is a variable that gets the next value in every iteration. You can name it anything.

### 2.2 Looping over a list

A **list** is a group of values in `[ ]` (full details on Day 8).

```python
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")
# Output:
# I like apple
# I like banana
# I like cherry
```

> **Tip:** Use a **plural** name for the collection and a **singular** name for the item:
> `for student in students`, `for price in prices`.

### 2.3 Code after the loop

Only the indented lines repeat:

```python
for n in [1, 2, 3]:
    print(n)
print("Done!")      # runs once, after the loop
# Output:
# 1
# 2
# 3
# Done!
```

---

## 3. `range()` — a sequence of numbers

`range()` creates numbers on demand. It is used with `for` to repeat something N times.

| Form | Numbers produced |
|---|---|
| `range(stop)` | `0, 1, ..., stop-1` |
| `range(start, stop)` | `start, start+1, ..., stop-1` |
| `range(start, stop, step)` | `start, start+step, ...` (before `stop`) |

Like slicing, **`stop` is not included**.

```python
for i in range(5):
    print(i, end=" ")
# Output: 0 1 2 3 4

for i in range(1, 6):
    print(i, end=" ")
# Output: 1 2 3 4 5

for i in range(0, 20, 5):
    print(i, end=" ")
# Output: 0 5 10 15

for i in range(10, 0, -2):     # counting down: negative step
    print(i, end=" ")
# Output: 10 8 6 4 2

for i in range(5, 0, -1):
    print(i, end=" ")
print("Lift off!")
# Output: 5 4 3 2 1 Lift off!
```

To see a range as a list: `list(range(1, 6))` → `[1, 2, 3, 4, 5]`.
`len(range(1, 6))` → `5`.

Just repeat N times (you don't need the number) — use `_` as the variable name:

```python
for _ in range(3):
    print("Hip hip hooray!")
# Output: (3 times) Hip hip hooray!
```

Real example — multiplication table:

```python
number = 7
for i in range(1, 11):
    print(f"{number} x {i:>2} = {number * i:>3}")
# Output:
# 7 x  1 =   7
# 7 x  2 =  14
# ...
# 7 x 10 =  70
```

---

## 4. The `while` loop

A `while` loop repeats **as long as** its condition is `True`. It checks the condition
**before every iteration**.

```python
count = 1
while count <= 3:
    print(f"Count is {count}")
    count += 1          # IMPORTANT: change the variable, or the loop never ends!
print("Finished")
# Output:
# Count is 1
# Count is 2
# Count is 3
# Finished
```

Real example — savings goal (we don't know in advance how many months):

```python
savings = 0
month = 0
while savings < 1000:
    savings += 150
    month += 1
print(f"Goal reached after {month} months: {savings}")
# Output: Goal reached after 7 months: 1050
```

Real example — digits of a number (any length):

```python
n = 4729
digit_sum = 0
while n > 0:
    digit_sum += n % 10     # take the last digit
    n //= 10                # remove the last digit
print(digit_sum)
# Output: 22
```

### `while` with `input()`

```python
# Real program:
password = input("Password: ")
while password != "python123":
    print("Wrong, try again")
    password = input("Password: ")
print("Access granted")
```

### `for` or `while`?

- Going through items, or a known number of times → **`for`**
- Repeating until something happens → **`while`**

---

## 5. `break` and `continue`

### 5.1 `break` — leave the loop **now**

```python
for number in [3, 8, 12, 5, 20]:
    if number > 10:
        print(f"Found a number over 10: {number}")
        break
    print(f"{number} is small")
# Output:
# 3 is small
# 8 is small
# Found a number over 10: 12
```

### 5.2 `continue` — skip to the **next** iteration

```python
for number in range(1, 8):
    if number % 2 == 0:
        continue            # skip even numbers
    print(number, end=" ")
# Output: 1 3 5 7
```

> **Analogy:** You're reading a pile of letters. `continue` = "this one is spam, throw it away,
> take the next one". `break` = "I found the letter I was looking for, stop reading".

Real example — skip bad data:

```python
scores = ["85", "abc", "92", "", "78"]
total = 0
for text in scores:
    if not text.isdigit():
        print(f"Skipping invalid value: {text!r}")
        continue
    total += int(text)
print("Total:", total)
# Output:
# Skipping invalid value: 'abc'
# Skipping invalid value: ''
# Total: 255
```

(`{text!r}` shows the value with quotes, so you can see an empty string.)

---

## 6. `else` on loops

Loops can have an `else` block. It runs **only if the loop finished normally — without `break`**.

```python
numbers = [4, 9, 15, 22]
for n in numbers:
    if n < 0:
        print("Found a negative number")
        break
else:
    print("No negative numbers")
# Output: No negative numbers
```

Think of the loop `else` as **"no break"**. It's perfect for searches:

```python
# Is 29 a prime number?
n = 29
for divisor in range(2, n):
    if n % divisor == 0:
        print(f"{n} is not prime (divisible by {divisor})")
        break
else:
    print(f"{n} is prime")
# Output: 29 is prime
```

It also works with `while`:

```python
attempts = 0
while attempts < 3:
    attempts += 1
    # (pretend the login failed)
else:
    print("Account locked")
# Output: Account locked
```

---

## 7. Nested loops

A loop inside a loop. The **inner** loop runs completely for **each** iteration of the
**outer** loop.

```python
for row in range(1, 4):
    for col in range(1, 4):
        print(f"({row},{col})", end=" ")
    print()     # new line after each row
# Output:
# (1,1) (1,2) (1,3)
# (2,1) (2,2) (2,3)
# (3,1) (3,2) (3,3)
```

> **Analogy:** A **clock**: the minute hand (inner loop) goes around 60 times for each
> single step of the hour hand (outer loop).

Total iterations = outer × inner (3 × 3 = 9). Be careful: nested loops get slow with big data.

Real example — a multiplication grid:

```python
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i * j:4}", end="")
    print()
# Output:
#    1   2   3   4   5
#    2   4   6   8  10
#    3   6   9  12  15
#    4   8  12  16  20
#    5  10  15  20  25
```

`break` only leaves the **innermost** loop it's in.

---

## 8. Pattern printing

A classic way to practise nested loops (and a common interview warm-up).

### 8.1 Right triangle

```python
size = 4
for row in range(1, size + 1):
    print("*" * row)
# Output:
# *
# **
# ***
# ****
```

Same with nested loops (the "manual" way):

```python
for row in range(1, size + 1):
    for _ in range(row):
        print("*", end="")
    print()
```

### 8.2 Pyramid

```python
size = 4
for row in range(1, size + 1):
    spaces = " " * (size - row)
    stars = "*" * (2 * row - 1)
    print(spaces + stars)
# Output:
#    *
#   ***
#  *****
# *******
```

### 8.3 Number triangle

```python
for row in range(1, 5):
    for n in range(1, row + 1):
        print(n, end=" ")
    print()
# Output:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
```

### 8.4 Hollow square

```python
size = 4
for row in range(size):
    if row == 0 or row == size - 1:
        print("* " * size)
    else:
        print("* " + "  " * (size - 2) + "* ")
# Output:
# * * * *
# *     *
# *     *
# * * * *
```

**Strategy for any pattern:** for each row, ask: *how many spaces? how many symbols?* Write a
small table (row 1 → 3 spaces, 1 star; row 2 → 2 spaces, 3 stars...) and find the formula.

---

## 9. `enumerate()` — index and value together

Often you need the **position** and the **item**. Don't do this:

```python
names = ["Ana", "Ben", "Chen"]
for i in range(len(names)):       # works, but not "Pythonic"
    print(i, names[i])
```

Do this:

```python
for i, name in enumerate(names):
    print(i, name)
# Output:
# 0 Ana
# 1 Ben
# 2 Chen

for position, name in enumerate(names, start=1):    # start counting at 1
    print(f"{position}. {name}")
# Output:
# 1. Ana
# 2. Ben
# 3. Chen
```

---

## 10. `zip()` — loop over several sequences together

`zip()` pairs up items from two (or more) sequences, like a **zipper** joining two sides.

```python
products = ["Milk", "Bread", "Eggs"]
prices = [1.20, 2.50, 3.10]
for product, price in zip(products, prices):
    print(f"{product:<6} {price:.2f}")
# Output:
# Milk   1.20
# Bread  2.50
# Eggs   3.10
```

`zip()` stops at the **shortest** sequence. In Python 3.10+ you can use
`zip(a, b, strict=True)` to get an error if the lengths are different.

Combining both:

```python
for rank, (name, score) in enumerate(zip(["Ana", "Ben"], [95, 88]), start=1):
    print(rank, name, score)
# Output:
# 1 Ana 95
# 2 Ben 88
```

---

## 11. Accumulator and counter patterns

These are the most common loop patterns. Learn them by heart.

### 11.1 Accumulator (sum / total)

1. Create a variable **before** the loop with a starting value.
2. Update it **inside** the loop.
3. Use it **after** the loop.

```python
cart = [12.99, 5.49, 3.00, 20.00]
total = 0                       # 1. start
for price in cart:
    total += price              # 2. update
print(f"Total: {total:.2f}")    # 3. use
# Output: Total: 41.48
```

(Python also has the built-in `sum(cart)`, but you must understand the pattern.)

### 11.2 Counter

```python
scores = [45, 78, 90, 52, 66, 38]
passed = 0
for score in scores:
    if score >= 50:
        passed += 1
print(f"{passed} of {len(scores)} students passed")
# Output: 4 of 6 students passed
```

### 11.3 Building a string

```python
word = "python"
result = ""
for letter in word:
    result = letter + result     # add each letter at the FRONT
print(result)
# Output: nohtyp
```

### 11.4 Finding the maximum (or minimum)

```python
temperatures = [18, 24, 21, 30, 27]
highest = temperatures[0]        # start with the first value
for t in temperatures:
    if t > highest:
        highest = t
print("Highest:", highest)
# Output: Highest: 30
```

(Built-in: `max(temperatures)`.)

### 11.5 Building a list

```python
squares = []
for n in range(1, 6):
    squares.append(n ** 2)       # add to the end of the list
print(squares)
# Output: [1, 4, 9, 16, 25]
```

### 11.6 Average

```python
grades = [7.5, 8.0, 6.5, 9.0]
total = 0
for g in grades:
    total += g
average = total / len(grades)
print(f"Average: {average:.2f}")
# Output: Average: 7.75
```

---

## 12. Infinite loops and how to avoid them

An **infinite loop** never stops. Usually it's a bug:

```python
count = 1
while count <= 5:
    print(count)
    # forgot count += 1  ->  prints 1 forever!
```

**How to stop a running program:** press **`Ctrl+C`** in the terminal
(`KeyboardInterrupt`).

How to avoid them:

1. Make sure the loop variable **changes** inside a `while` loop.
2. Make sure the condition can actually become `False` (watch out: `while x != 10` with
   `x += 3` starting at 0 → 0, 3, 6, 9, 12... never equals 10! Use `while x < 10`).
3. Prefer `for` when you know the number of iterations.
4. Add a **safety limit** for risky loops.

### Intentional infinite loop: `while True` + `break`

Sometimes "loop forever until something happens" is exactly what you want — like a menu:

```python
# Real program:
while True:
    choice = input("Command (add/list/quit): ")
    if choice == "quit":
        print("Bye!")
        break
    print(f"You chose {choice}")
```

With a safety limit:

```python
MAX_TRIES = 3
tries = 0
while True:
    tries += 1
    guess = 4 + tries          # pretend the user guessed 5, 6, 7...
    if guess == 7:
        print(f"Correct after {tries} tries!")
        break
    if tries >= MAX_TRIES:
        print("Out of tries")
        break
# Output: Correct after 3 tries!
# (change MAX_TRIES to 2 and you get: Out of tries)
```

### The walrus operator in a `while` loop

```python
# Real program: keep reading until the user enters an empty line
while (line := input("Item (empty to stop): ")) != "":
    print(f"Added {line}")
```

---

## ⚠️ Common mistakes

**1. Off-by-one with `range`**

```python
for i in range(1, 10):      # ❌ 1..9, the 10 is missing
for i in range(1, 11):      # ✅ 1..10
```

**2. Forgetting to update the `while` variable**

```python
i = 0
while i < 5:
    print(i)                # ❌ infinite loop
i = 0
while i < 5:
    print(i)
    i += 1                  # ✅
```

**3. Resetting the accumulator inside the loop**

```python
for price in [10, 20, 30]:
    total = 0               # ❌ reset every time
    total += price
print(total)                # 30 (wrong)

total = 0                   # ✅ before the loop
for price in [10, 20, 30]:
    total += price
print(total)                # 60
```

**4. Printing inside the loop when you want one result**

```python
total = 0
for n in [1, 2, 3]:
    total += n
    print(total)            # ❌ prints 1, 3, 6
total = 0
for n in [1, 2, 3]:
    total += n
print(total)                # ✅ prints 6 (not indented)
```

**5. `range(len(...))` when you don't need the index**

```python
for i in range(len(names)):
    print(names[i])         # ❌ works, but clumsy
for name in names:
    print(name)             # ✅
for i, name in enumerate(names):   # ✅ if you need the index
    print(i, name)
```

**6. Changing a list while looping over it**

```python
nums = [1, 2, 3, 4]
for n in nums:
    if n % 2 == 0:
        nums.remove(n)      # ❌ skips items, unpredictable
# ✅ build a new list instead (more on Day 8 and Day 13)
odds = []
for n in nums:
    if n % 2 != 0:
        odds.append(n)
```

**7. Wrong indentation of the loop `else`**

```python
for n in [1, 2, 3]:
    if n == 5:
        break
    else:                   # ❌ this is the if's else (runs every iteration)
        print("not found")
for n in [1, 2, 3]:
    if n == 5:
        break
else:                       # ✅ lined up with `for`
    print("not found")
```

**8. A `!=` condition that skips over the target**

```python
x = 0
while x != 10:              # ❌ 0, 3, 6, 9, 12, ... forever
    x += 3
x = 0
while x < 10:               # ✅
    x += 3
```

---

## 📋 Cheat sheet

```python
# for over a sequence
for item in items: ...
for ch in "text": ...

# range
range(5)            # 0 1 2 3 4
range(2, 6)         # 2 3 4 5
range(0, 10, 3)     # 0 3 6 9
range(5, 0, -1)     # 5 4 3 2 1
for _ in range(3): ...      # repeat 3 times

# while
while condition:
    ...
    # update something!

# control
break               # exit the loop
continue            # skip to next iteration
for ...:            # else = "no break"
    ...
else:
    ...

# enumerate / zip
for i, item in enumerate(items, start=1): ...
for a, b in zip(list_a, list_b): ...

# patterns
total = 0
for x in data: total += x            # accumulator
count = 0
for x in data:
    if cond: count += 1               # counter
result = []
for x in data: result.append(x * 2)   # build a list
while True:                           # loop until break
    if done: break

# Stop a stuck program: Ctrl+C
```

---

## 💼 Interview questions

**Q1. What is the difference between `for` and `while` loops?**
A `for` loop iterates over the items of an iterable (string, list, range, ...) — the number of
iterations is defined by the data. A `while` loop repeats as long as a condition is true;
it's used when the number of iterations is unknown in advance.

**Q2. What is the difference between `break`, `continue` and `pass`?**
`break` exits the loop immediately. `continue` skips the rest of the current iteration and
goes to the next one. `pass` does nothing at all — it's a placeholder for an empty block.

**Q3. When does the `else` block of a loop run?**
When the loop ends normally — that is, the `for` ran out of items or the `while` condition
became false — **without** hitting `break`. It's useful for search loops ("not found").

**Q4. What do `enumerate()` and `zip()` do?**
`enumerate(seq, start=0)` yields `(index, item)` pairs. `zip(a, b, ...)` yields tuples that
combine items at the same position from several iterables, stopping at the shortest
(or raising an error with `strict=True`).

**Q5. Does `range(1, 10)` include 10? Is `range` a list?**
No — the stop value is excluded, so it's 1..9. `range` is not a list: it's a lazy sequence
object that calculates numbers on demand, so `range(10**9)` uses almost no memory.

**Q6. How would you avoid an infinite loop?**
Make sure the loop condition can become false (update the loop variable; prefer `<` over
`!=`), prefer `for` loops when the count is known, add a maximum-iterations safety counter,
and when using `while True` make sure every path eventually reaches `break`. Use `Ctrl+C`
to stop a stuck program.

---

## ✅ Checklist before moving on

- [ ] I can loop over a string, a list and a `range()`
- [ ] I know `range(start, stop, step)` and that `stop` is excluded
- [ ] I can count down with a negative step
- [ ] I can write a `while` loop that ends properly
- [ ] I know what `break` and `continue` do
- [ ] I can explain the loop `else` ("no break")
- [ ] I can write nested loops and print a triangle and a pyramid
- [ ] I use `enumerate()` instead of `range(len(...))`
- [ ] I can loop over two lists together with `zip()`
- [ ] I know the accumulator, counter and max-finding patterns
- [ ] I know how to avoid infinite loops and how to stop one with `Ctrl+C`
- [ ] I ran `examples.py` and solved `exercises.py`
- [ ] 🎉 Week 1 almost done — tomorrow is Project day!

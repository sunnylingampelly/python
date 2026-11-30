# Day 7 — Project 1: Week 1 Review + Three Mini Projects

**Date:** Monday 7 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Review **all** the key ideas from Week 1 (Days 1–6) in one place.
- Build **three small programs** using only what you know:
  1. A number guessing game
  2. A menu-driven calculator
  3. An ATM simulator
- Practise the most important skill of a programmer: **breaking a big problem into small steps**.
- Test yourself with the 20-question quiz in `review_quiz.md`.

> 🛑 **Important rule for today:** Try to build each project **yourself first**, before you open the
> reference files (`project1_guessing_game.py`, `project2_calculator.py`, `project3_atm.py`).
> Your code will be different from mine — and that is completely fine. If your program works and
> you understand every line, you win. Only open the reference file when you are finished or truly stuck
> for more than 20–30 minutes.

### Suggested plan for today

| Time | Activity |
|---|---|
| 30 min | Read the Week 1 recap below. Run small snippets in the REPL. |
| 30 min | Project 1 — Guessing game |
| 35 min | Project 2 — Calculator |
| 40 min | Project 3 — ATM simulator |
| 15 min | `review_quiz.md` — answer on paper, then check |

---

## 🔁 Part 1 — Week 1 recap

### Day 1 — How Python runs, `print`, comments

Python reads your file **from top to bottom, one line at a time**. If a line has an error, Python stops there.

```python
# This is a comment. Python ignores it.
print("Hello, world!")          # Output: Hello, world!
print("A", "B", "C")            # Output: A B C
print("A", "B", sep="-")        # Output: A-B
print("No new line", end=" ")   # the next print continues on the same line
print("here")                   # Output: No new line here
```

- `print()` shows text on the screen.
- `sep=` changes what goes **between** items (default is a space).
- `end=` changes what goes at the **end** (default is a new line `"\n"`).

### Day 2 — Variables, types, `input()`

A **variable** is a name (label) that points to a value. Think of a sticky note with a name stuck on a box.

```python
name = "Asha"        # str   (text)
age = 25             # int   (whole number)
height = 1.62        # float (decimal number)
is_student = True    # bool  (True or False)
nothing = None       # NoneType (no value)

print(type(age))     # Output: <class 'int'>
```

**`input()` always returns a string.** You must convert it if you need a number:

```python
age_text = input("Your age: ")   # user types 25 -> "25" (a string!)
age = int(age_text)              # 25 (an int)
price = float(input("Price: "))  # user types 9.99 -> 9.99
```

Type conversion functions: `int()`, `float()`, `str()`, `bool()`.

```python
print(int("42") + 1)     # Output: 43
print(str(42) + "1")     # Output: 421
print(int(3.9))          # Output: 3   (cuts the decimal, does NOT round)
print(bool(0), bool(""), bool("hi"))  # Output: False False True
```

### Day 3 — Operators and math

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+ - *` | add, subtract, multiply | `7 * 2` | `14` |
| `/` | true division (always float) | `7 / 2` | `3.5` |
| `//` | floor division | `7 // 2` | `3` |
| `%` | remainder (modulo) | `7 % 2` | `1` |
| `**` | power | `2 ** 3` | `8` |
| `== != < > <= >=` | comparison → `bool` | `5 >= 3` | `True` |
| `and or not` | logic | `True and False` | `False` |

```python
balance = 100
balance += 50          # same as balance = balance + 50  -> 150
balance -= 30          # -> 120

import math
print(math.sqrt(16))   # Output: 4.0
print(round(3.14159, 2))  # Output: 3.14
print(abs(-7))         # Output: 7
```

Useful tricks you will use today:
- `n % 2 == 0` → `n` is even.
- `x // 10` removes the last digit; `x % 10` gives the last digit.

### Day 4 — Strings and f-strings

```python
word = "Python"
print(word[0])        # Output: P
print(word[-1])       # Output: n
print(word[0:3])      # Output: Pyt
print(len(word))      # Output: 6
print(word.upper())   # Output: PYTHON
print("  hi  ".strip())   # Output: hi
print("42".isdigit())     # Output: True
print("a,b,c".split(","))  # Output: ['a', 'b', 'c']
```

**f-strings** are the best way to build text with values inside:

```python
name = "Ravi"
balance = 1234.5
print(f"Hello {name}, your balance is ${balance:,.2f}")
# Output: Hello Ravi, your balance is $1,234.50
```

- `:.2f` → 2 decimal places
- `:,` → thousands separator
- `:>10` → right-align in 10 spaces

### Day 5 — Conditionals: `if / elif / else` and `match`

```python
score = 72
if score >= 90:
    grade = "A"
elif score >= 70:
    grade = "B"
else:
    grade = "C"
print(grade)    # Output: B
```

- Python checks the conditions **from top to bottom** and runs **only the first** one that is `True`.
- Indentation (4 spaces) shows which lines belong to the `if`.

`match` is a clean way to compare one value with many options:

```python
choice = "2"
match choice:
    case "1":
        print("Deposit")
    case "2":
        print("Withdraw")     # Output: Withdraw
    case "q" | "Q":
        print("Quit")
    case _:
        print("Unknown")      # _ means "anything else"
```

### Day 6 — Loops

**`for` loop** — when you know what you loop over:

```python
for i in range(1, 4):
    print(i, end=" ")       # Output: 1 2 3
print()

for index, letter in enumerate("abc", start=1):
    print(index, letter)    # 1 a / 2 b / 3 c
```

**`while` loop** — when you loop **until something happens**:

```python
attempts = 0
while attempts < 3:
    attempts += 1
    print("Attempt", attempts)
```

**`while True` + `break`** — the classic "menu loop" pattern. We will use it in **all three projects** today:

```python
while True:
    command = input("Type q to quit: ")
    if command == "q":
        break           # leave the loop
    print("You typed", command)
```

- `break` → exit the loop now.
- `continue` → skip the rest of this round and go to the next round.
- `for ... else` → the `else` runs only if the loop did **not** `break`.

---

## 🧩 Part 2 — How to build a program (the method)

Before writing any code, do these 4 steps. This is how professional developers work.

1. **Understand** — Write in plain English what the program must do. What does the user type? What does the program show?
2. **Plan** — Write the steps as comments (this is called *pseudocode*).
3. **Build small** — Write a few lines, run them, check they work. Then add more. Never write 100 lines and then run for the first time.
4. **Test** — Try normal input, wrong input (letters instead of numbers), and edge cases (0, negative numbers, very big numbers).

### Safe number input (without functions or try/except yet)

Users make mistakes. If the user types `abc` and you call `int("abc")`, Python crashes with `ValueError`.
We have not learned `try/except` yet (Day 17), so we check the text **before** converting:

```python
text = input("Enter a whole number: ").strip()
if text.isdigit():
    number = int(text)
    print("OK:", number)
else:
    print("That is not a whole number!")
```

`"42".isdigit()` → `True`, `"4a".isdigit()` → `False`, `"-5".isdigit()` → `False` (the minus sign is not a digit!).

For decimal numbers you can use a small trick: remove one dot, then check `isdigit()`:

```python
text = "12.50"
if text.replace(".", "", 1).isdigit():
    amount = float(text)     # 12.5
```

> 💡 This trick does not accept negative numbers. For an ATM or calculator that is often what we want anyway.
> We will learn a much better way (`try/except`) on Day 17.

---

## 🎲 Project 1 — Number guessing game

### Requirements

- The computer picks a secret random number from **1 to 100**.
- The player has **7 attempts**.
- After each guess, the program says **"Too high"** or **"Too low"**.
- If the player guesses correctly, show **how many attempts** they used.
- If the player runs out of attempts, show the secret number.
- If the player types something that is not a number, show a message and **do not count** it as an attempt.
- At the end, ask: "Play again? (y/n)".

### Example run

```
=== Number Guessing Game ===
I am thinking of a number between 1 and 100.
You have 7 attempts.
Attempt 1/7 - your guess: 50
Too high!
Attempt 2/7 - your guess: hello
Please type a whole number.
Attempt 2/7 - your guess: 25
Too low!
Attempt 3/7 - your guess: 37
Correct! You found it in 3 attempts.
Play again? (y/n): n
Thanks for playing!
```

### Step-by-step plan

1. `import random` and create the secret number with `random.randint(1, 100)`.
2. Create `attempts = 0` and `max_attempts = 7`.
3. Use a `while attempts < max_attempts:` loop.
4. Inside: ask for input, check it with `.isdigit()`. If not a digit → print a message and `continue`.
5. Convert to `int`, add 1 to `attempts`.
6. Compare with `if / elif / else`: too low, too high, or correct (`break`).
7. After the loop, find out if the player won or lost. Tip: use a variable `won = False` and set it to `True` when they guess correctly. (Or use `while ... else`!)
8. Wrap everything in an outer `while True:` loop for "play again".

### Hints

- `random.randint(1, 100)` includes **both** 1 and 100.
- While you are testing, print the secret number at the start so you can check your logic. Remove it later!
- Check that the guess is between 1 and 100. If not, tell the user.

### Extension ideas ⭐

- Let the player choose a difficulty: Easy (1–50, 10 attempts), Medium (1–100, 7), Hard (1–500, 9).
- Say "Very close!" when the guess is within 5 of the secret.
- Keep a **best score** (fewest attempts) across games.
- Reverse game: **you** think of a number and the **computer** guesses it (hint: binary search — always guess the middle).

---

## 🧮 Project 2 — Menu-driven calculator

### Requirements

- Show a menu:
  ```
  1. Add        2. Subtract   3. Multiply
  4. Divide     5. Power      6. Remainder
  7. Square root
  0. Quit
  ```
- Ask the user for a choice, then ask for the numbers.
- Show the result with a nice f-string, e.g. `12.0 / 5.0 = 2.4`.
- **Division by zero** must not crash: show a friendly message.
- Square root of a negative number must not crash.
- Invalid menu choice → show a message and show the menu again.
- Keep running until the user chooses `0`.
- Bonus: keep a **history** of results and show it when the user quits.

### Step-by-step plan

1. `import math`.
2. Start a `while True:` loop. Print the menu.
3. Read the choice with `input().strip()`.
4. If choice is `"0"` → `break`.
5. If the choice is not one of the valid options → print a message and `continue`.
6. Ask for the first number. If the operation needs two numbers, ask for the second one.
7. Use `match choice:` to do the right calculation.
8. Print the result. Add a text line to a `history` list with `history.append(...)`.
9. After the loop, print the history using `for` and `enumerate`.

### Hints

- To accept negative numbers and decimals, you can check like this:
  ```python
  check = text.replace("-", "", 1).replace(".", "", 1)
  if check.isdigit(): ...
  ```
  (It is not perfect — `"5-"` would pass — but it is good enough for this week.)
- `math.sqrt(x)` gives an error for negative `x`. Check `x < 0` first.
- You can test the choice with `if choice not in ("1", "2", "3", ...)`.

### Extension ideas ⭐

- Add more operations: percentage, average of many numbers, factorial (`math.factorial`).
- Let the user type a full expression like `12 * 5` and use `.split()` to separate the parts.
- Use the **last result** as the first number of the next calculation (like a real calculator's "ANS" key).

---

## 🏧 Project 3 — ATM simulator

### Requirements

- The account has a **PIN** (for example `"1234"`) and a starting **balance** (for example `1000.00`).
- The user has **3 tries** to enter the correct PIN. After 3 wrong tries → "Card blocked" and the program ends.
- After a correct PIN, show the menu:
  ```
  1. Check balance
  2. Deposit
  3. Withdraw
  4. Mini statement
  5. Change PIN
  6. Exit
  ```
- **Deposit:** amount must be positive.
- **Withdraw:** amount must be positive, a multiple of 10 (the machine only has notes), and not more than the balance. Also a **daily limit** (for example 500).
- **Mini statement:** show the last 5 transactions.
- **Change PIN:** ask for the old PIN, then the new PIN twice. The new PIN must be 4 digits.
- Show money always with 2 decimals: `f"{balance:,.2f}"`.

### Example run

```
=== Welcome to PyBank ATM ===
Enter your PIN: 1111
Wrong PIN. 2 tries left.
Enter your PIN: 1234
Login successful!

1. Check balance  2. Deposit  3. Withdraw
4. Mini statement 5. Change PIN 6. Exit
Choose: 3
Amount to withdraw: 125
Amount must be a multiple of 10.
...
```

### Step-by-step plan

1. Create variables: `pin`, `balance`, `daily_limit`, `withdrawn_today`, `transactions` (an empty list).
2. **Login:** `for attempt in range(1, 4):` ask the PIN. If correct → set `logged_in = True` and `break`.
   Otherwise tell the user how many tries are left.
3. If not logged in → print "Card blocked" and stop.
   (Use `if logged_in:` around the menu part, or use `for ... else`.)
4. **Menu loop:** `while True:` show menu, read choice, use `match`.
5. For each option, **check the input first**, then update `balance` and `transactions`.
6. For the mini statement, use slicing: `transactions[-5:]` gives the last 5 items.

### Hints

- Store each transaction as a string like `"Deposit   +200.00"`. Simple and enough for today.
- To stop the whole program without functions, use a variable like `logged_in` and put the menu inside `if logged_in:`.
- Order of checks for withdraw: is it a number? → is it > 0? → multiple of 10? → ≤ balance? → ≤ daily limit left?

### Extension ideas ⭐

- Add a **transfer** option to a second account (another balance variable).
- Add a fee of 2.00 for withdrawals above 300.
- Ask "Do you want a receipt?" and print a nice receipt box with `"=" * 30`.

---

## ⚠️ Common mistakes

**1. Forgetting that `input()` returns a string**

```python
# ❌ Wrong
guess = input("Guess: ")
if guess > 50:          # TypeError: '>' not supported between 'str' and 'int'
    ...

# ✅ Right
guess = int(input("Guess: "))
if guess > 50:
    ...
```

**2. Converting before checking**

```python
# ❌ Wrong - crashes if the user types "abc"
number = int(input("Number: "))

# ✅ Right - check first
text = input("Number: ")
if text.isdigit():
    number = int(text)
```

**3. Creating the random number inside the loop**

```python
# ❌ Wrong - the secret changes every guess!
while True:
    secret = random.randint(1, 100)
    guess = int(input("Guess: "))

# ✅ Right - create it once, before the loop
secret = random.randint(1, 100)
while True:
    guess = int(input("Guess: "))
```

**4. Comparing with `=` instead of `==`**

```python
# ❌ Wrong
if choice = "1":        # SyntaxError

# ✅ Right
if choice == "1":
```

**5. Infinite loop: forgetting to update the counter**

```python
# ❌ Wrong - attempts never changes, loop never ends
attempts = 0
while attempts < 3:
    print("Try")

# ✅ Right
attempts = 0
while attempts < 3:
    print("Try")
    attempts += 1
```

**6. Comparing the PIN as a number**

```python
# ❌ Risky - "0123" becomes 123 and loses the leading zero
pin = 123
if int(entered) == pin: ...

# ✅ Better - a PIN is a code, not a number to calculate with; keep it as a string
pin = "0123"
if entered == pin: ...
```

---

## 📋 Cheat sheet — Week 1 in one table

| Need | Code |
|---|---|
| Show text | `print("Hi", name, sep=" ", end="\n")` |
| Ask user | `text = input("Prompt: ")` |
| Text → number | `int(text)`, `float(text)` |
| Is it digits? | `text.isdigit()` |
| Clean input | `text.strip().lower()` |
| Random number | `import random` → `random.randint(1, 100)` |
| Round money | `f"{amount:,.2f}"` |
| Even number? | `n % 2 == 0` |
| Many choices | `if / elif / else` or `match` |
| Repeat N times | `for i in range(n):` |
| Repeat until | `while condition:` |
| Menu loop | `while True:` … `break` |
| Skip this round | `continue` |
| Add to list | `history.append(item)` |
| Last 5 items | `items[-5:]` |
| Number + index | `for i, item in enumerate(items, start=1):` |

---

## 💼 Interview questions

**Q1. What is the difference between `/` and `//`?**
A: `/` is true division and always returns a float (`7 / 2 = 3.5`). `//` is floor division; it rounds down to the nearest whole number (`7 // 2 = 3`, `-7 // 2 = -4`).

**Q2. What does `input()` return?**
A: Always a string (`str`), even if the user types a number. You need `int()` or `float()` to convert it.

**Q3. When would you use `while` instead of `for`?**
A: Use `for` when you know what you are looping over (a range, a string, a list). Use `while` when you loop until a condition changes and you don't know how many rounds it will take (e.g. "until the user guesses correctly").

**Q4. What is the difference between `break` and `continue`?**
A: `break` exits the loop completely. `continue` skips the rest of the current round and starts the next round.

**Q5. What is a truthy / falsy value?**
A: In an `if`, Python treats some values as `False`: `0`, `0.0`, `""`, `None`, `False`, and empty collections like `[]`. Everything else is truthy.

**Q6. Why is a PIN better stored as a string than an int?**
A: Because a PIN is an identifier, not a quantity. As an int, leading zeros are lost (`"0123"` → `123`), and you never do math with it.

---

## ✅ Checklist before moving on

- [ ] I can explain the difference between `int`, `float`, `str` and `bool`.
- [ ] I know `input()` returns a string and I can convert it safely.
- [ ] I can write `if / elif / else` and `match` statements.
- [ ] I can use `for` with `range()` and `enumerate()`.
- [ ] I can write a `while True:` menu loop with `break`.
- [ ] I built the guessing game **myself** (before looking at the reference).
- [ ] I built the calculator **myself**.
- [ ] I built the ATM simulator **myself**.
- [ ] I added at least **one extension idea** to one project.
- [ ] I scored at least 15/20 on `review_quiz.md`.
- [ ] I wrote 3 lines in `my_log.md`.

Tomorrow (Day 8) we start **Week 2: Data structures**, beginning with **lists** — you already used them a little today with `append()` and slicing!

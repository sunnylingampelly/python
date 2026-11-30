# Day 5 — Conditionals: `if`, `elif`, `else` and `match`

**Date:** Saturday 5 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Make decisions with `if`, `elif` and `else`
- Write **nested** `if` statements (and know when to avoid them)
- Understand **truthy** and **falsy** values in conditions
- Combine conditions with `and`, `or`, `not`
- Write one-line decisions with the **ternary (conditional) expression**
- Use `match`-`case` with literals, `|`, guards (`if`) and captures
- Recognise and fix **common logic bugs**

---

## 1. Why do we need conditionals?

Until now, every line of our programs ran, top to bottom. Real programs must **choose**:

- If the password is correct → log in, **otherwise** → show an error
- If the cart total is over €50 → free delivery
- If the score is 90+ → grade A, 80+ → B, ...

> **Analogy:** A conditional is like a **fork in the road**. You look at a sign (the condition)
> and choose which way to go.

---

## 2. The `if` statement

```python
temperature = 31
if temperature > 30:
    print("It's hot! Drink water.")
print("Have a nice day")
# Output:
# It's hot! Drink water.
# Have a nice day
```

The parts:

```
if  temperature > 30  :
│   └── condition ──┘ └── colon (required!)
│
└──     print(...)     ← indented block (4 spaces): runs only if the condition is True
```

If the condition is `False`, the indented block is **skipped**:

```python
temperature = 18
if temperature > 30:
    print("It's hot! Drink water.")    # skipped
print("Have a nice day")
# Output: Have a nice day
```

A block can have many lines. All must have the same indentation:

```python
balance = 500
withdraw = 200
if withdraw <= balance:
    balance -= withdraw
    print("Please take your cash")
    print(f"New balance: {balance}")
# Output:
# Please take your cash
# New balance: 300
```

---

## 3. `if` ... `else`

`else` runs when the condition is `False`. Exactly **one** of the two blocks runs.

```python
age = 15
if age >= 18:
    print("You can vote")
else:
    print("Too young to vote")
# Output: Too young to vote
```

Real example — even or odd:

```python
number = 7
if number % 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
# Output: 7 is odd
```

---

## 4. `if` ... `elif` ... `else`

`elif` means "else if". Use it when you have **more than two** options.
Python checks the conditions **from top to bottom** and runs **only the first** block whose
condition is `True`. The rest are skipped.

```python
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
# Output: Score 84 -> grade B
```

Because `84 >= 90` is False, Python checks `84 >= 80` → True → `grade = "B"` → done.
It never checks `>= 70` even though that is also true.

> **Analogy:** `elif` is like a **queue of doors**. You try door 1; if it's locked you try door 2,
> and so on. You walk through the **first** open door and stop. `else` is the emergency exit
> that is always open.

`else` is optional:

```python
traffic_light = "yellow"
if traffic_light == "green":
    print("Go")
elif traffic_light == "yellow":
    print("Slow down")
elif traffic_light == "red":
    print("Stop")
# Output: Slow down
```

### `elif` vs many separate `if`s

```python
score = 95
# Separate ifs: ALL are checked, several can run!
if score >= 90:
    print("A")
if score >= 80:
    print("B")
# Output:
# A
# B          <- wrong!

# elif: only the first true one runs
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
# Output: A   ✅
```

---

## 5. Nested `if`

You can put an `if` inside another `if`:

```python
has_account = True
password_ok = False
if has_account:
    if password_ok:
        print("Welcome back!")
    else:
        print("Wrong password")
else:
    print("Please sign up")
# Output: Wrong password
```

Nesting is fine for 2 levels. Deeper nesting is hard to read ("arrow code"). Often you can
**flatten** it with `and` or `elif`:

```python
# Deep nesting 😵
age = 25
has_licence = True
if age >= 18:
    if has_licence:
        print("You can rent a car")

# Flat ✅
if age >= 18 and has_licence:
    print("You can rent a car")
```

---

## 6. Truthy and falsy values

A condition doesn't have to be a real `True`/`False`. Python calls `bool()` on it.

| Falsy (act like False) | Truthy (act like True) |
|---|---|
| `False`, `None` | `True` |
| `0`, `0.0` | any other number: `1`, `-3`, `0.5` |
| `""` (empty string) | any non-empty string: `"a"`, `" "`, `"0"`, `"False"` |
| `[]`, `()`, `{}`, `set()` (empty collections) | non-empty collections |

This lets you write short, "Pythonic" checks:

```python
name = ""
if name:
    print(f"Hello, {name}")
else:
    print("Name is empty!")
# Output: Name is empty!

cart_items = 3
if cart_items:                  # same as: if cart_items != 0
    print("Go to checkout")
# Output: Go to checkout
```

⚠️ Careful when `0` is a **valid** value:

```python
discount = 0
if not discount:
    print("No discount given")   # also prints when discount is really 0!

discount = None                  # "no value yet"
if discount is None:             # ✅ clearer: check for None explicitly
    print("Discount not set")
```

---

## 7. Combining conditions

Use `and`, `or`, `not` from Day 3:

```python
age = 30
income = 2500
has_debt = False

if age >= 21 and income >= 2000 and not has_debt:
    print("Loan approved")
else:
    print("Loan rejected")
# Output: Loan approved
```

```python
day = "Sunday"
if day == "Saturday" or day == "Sunday":
    print("Weekend!")
# Output: Weekend!

# Cleaner with `in`:
if day in ("Saturday", "Sunday"):
    print("Weekend!")
# Output: Weekend!
```

Ranges with chained comparisons:

```python
hour = 14
if 9 <= hour < 17:
    print("The shop is open")
# Output: The shop is open
```

When you mix `and` and `or`, **use brackets** to show what you mean (remember: `and` binds
tighter than `or`):

```python
is_member = False
total = 120
has_coupon = True
if (is_member or has_coupon) and total > 100:
    print("You get 10% off")
# Output: You get 10% off
```

---

## 8. The ternary (conditional) expression

A short **one-line** `if/else` that **produces a value**:

```
value_if_true  if  condition  else  value_if_false
```

```python
age = 20
status = "adult" if age >= 18 else "minor"
print(status)
# Output: adult

items = 1
print(f"You have {items} {'item' if items == 1 else 'items'}")
# Output: You have 1 item

total = 45
delivery = 0 if total >= 50 else 4.99
print(f"Delivery: {delivery}")
# Output: Delivery: 4.99
```

Use it for **simple** choices between two values. If it gets long or nested, use a normal
`if/else` — readability counts!

```python
# ❌ Hard to read
grade = "A" if s >= 90 else "B" if s >= 80 else "C" if s >= 70 else "F"
```

---

## 9. `match` ... `case` (structural pattern matching, Python 3.10+)

`match` compares one value against several **patterns**. It's like a cleaner `if/elif` chain
when you check one variable against many fixed values.

> **Analogy:** A **sorting machine** at the post office: each letter goes into the first box
> whose label matches.

### 9.1 Basic match with literal values

```python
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
# Output: Stopping engine
```

- Each `case` is tried from top to bottom; the **first** match runs, then `match` ends.
  (No "fall-through" like `switch` in C/Java — no `break` needed.)
- `case _:` is the **wildcard**: it matches anything. Use it as the "else". Put it **last**.

### 9.2 Several values with `|` (OR pattern)

```python
day = "Sat"
match day:
    case "Mon" | "Tue" | "Wed" | "Thu" | "Fri":
        print("Work day")
    case "Sat" | "Sun":
        print("Weekend")
    case _:
        print("Not a day")
# Output: Weekend
```

### 9.3 Capture patterns — giving the value a name

A plain name in a `case` **captures** (stores) the value:

```python
http_status = 418
match http_status:
    case 200:
        print("OK")
    case 404:
        print("Not found")
    case other:
        print(f"Unhandled status: {other}")
# Output: Unhandled status: 418
```

⚠️ A bare name **always matches** (like `_`), so put it last. `case x:` does **not** compare
with a variable called `x` — it creates a new variable `x`!

### 9.4 Guards — `case pattern if condition`

A **guard** adds an extra `if` test to a case:

```python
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
# Output: Pleasant
```

### 9.5 Matching with `as`, and types

```python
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
# Output: A float
```

`int()` in a case means "is it an int?". `as number` captures the value.

### 9.6 Matching sequences (a preview)

`match` really shines when the value has a **structure**, for example the words of a command:

```python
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
# Output: You walk north
```

`["go", direction]` matches a list of exactly 2 words where the first is `"go"`, and captures
the second word as `direction`. You'll see more of this with lists (Day 8) and dicts (Day 10).

### 9.7 `if/elif` or `match`?

| Use `if/elif` when... | Use `match` when... |
|---|---|
| conditions are ranges or complex logic (`x > 5 and y < 3`) | you compare **one** value to many fixed options |
| only 2–3 branches | many branches, or you need to unpack a structure |

---

## 10. `pass` — an empty block

A block can't be empty. If you want to "do nothing" (for now), write `pass`:

```python
score = 50
if score > 100:
    pass        # TODO: handle bonus points later
else:
    print("Normal score")
# Output: Normal score
```

---

## 11. Real-world example: shipping cost calculator

```python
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
# Output: Shipping to UK: 6.99
```

---

## ⚠️ Common mistakes

**1. Forgetting the colon**

```python
if age >= 18          # ❌ SyntaxError: expected ':'
if age >= 18:         # ✅
```

**2. Using `=` instead of `==`**

```python
if score = 100:       # ❌ SyntaxError: invalid syntax. Maybe you meant '==' ...
if score == 100:      # ✅
```

**3. Wrong indentation**

```python
if age >= 18:
print("Adult")        # ❌ IndentationError: expected an indented block
if age >= 18:
    print("Adult")    # ✅
```

**4. Wrong order of `elif` conditions**

```python
score = 95
if score >= 60:       # ❌ 95 >= 60 is True -> "D" and stops
    grade = "D"
elif score >= 90:
    grade = "A"       # never reached!

if score >= 90:       # ✅ most specific / highest first
    grade = "A"
elif score >= 60:
    grade = "D"
```

**5. The "or" trap**

```python
color = "blue"
if color == "red" or "green":      # ❌ always True! ("green" is truthy)
    print("Warm colour")
if color == "red" or color == "green":   # ✅
    print("Warm colour")
if color in ("red", "green"):             # ✅ best
    print("Warm colour")
```

**6. Comparing strings without normalising**

```python
answer = " Yes"
if answer == "yes":                   # ❌ False (space and capital Y)
    print("OK")
if answer.strip().lower() == "yes":   # ✅
    print("OK")
```

**7. Comparing input() without converting**

```python
age = input("Age? ")    # "20"
if age >= 18:           # ❌ TypeError: '>=' not supported between 'str' and 'int'
age = int(input("Age? "))
if age >= 18:           # ✅
```

**8. Boundary bugs (off-by-one)**

```python
# Rule: "18 and over can vote"
if age > 18:            # ❌ 18-year-olds are excluded
if age >= 18:           # ✅
```

**9. Capture pattern instead of a comparison in `match`**

```python
EXIT_CODE = 0
match code:
    case EXIT_CODE:      # ❌ NOT a comparison: it captures ANY value into a new
        ...              #    variable EXIT_CODE (SyntaxError if more cases follow)
    case 0:              # ✅ use the literal value
        ...
```

**10. Using `is` to compare strings or numbers**

```python
if name is "Ana":       # ❌ unreliable
if name == "Ana":       # ✅
```

---

## 📋 Cheat sheet

```python
# if / elif / else
if condition:
    ...
elif other_condition:
    ...
else:
    ...

# Combine
if a and b: ...
if a or b: ...
if not a: ...
if 0 <= x < 10: ...
if x in ("a", "b", "c"): ...
if value is None: ...

# Truthy/falsy shortcuts
if text:        # not empty
if not text:    # empty
if count:       # not zero

# Ternary
result = "yes" if condition else "no"

# match
match value:
    case "a":
        ...
    case "b" | "c":          # OR
        ...
    case int() as n if n > 0:   # type + capture + guard
        ...
    case [first, second]:    # sequence pattern
        ...
    case other:              # capture anything (put last)
        ...
    case _:                  # wildcard / default (put last)
        ...

# Empty block
if x:
    pass
```

---

## 💼 Interview questions

**Q1. What is the difference between `if/elif/else` and several separate `if` statements?**
In an `if/elif/else` chain, at most one block runs — the first whose condition is true; the
rest aren't even checked. With separate `if`s, every condition is checked and several blocks
can run.

**Q2. What values are falsy in Python?**
`False`, `None`, zero of any numeric type (`0`, `0.0`, `0j`), and empty collections/sequences:
`""`, `[]`, `()`, `{}`, `set()`, `range(0)`. Everything else is truthy by default.

**Q3. What is the ternary operator in Python?**
A conditional expression: `x if condition else y`. It returns `x` when the condition is truthy,
otherwise `y`. Example: `status = "adult" if age >= 18 else "minor"`.

**Q4. How is `match` different from a `switch` statement in other languages?**
There's no fall-through (no `break` needed); the first matching case runs and the statement
ends. It does **structural** pattern matching: it can match types, sequences, mappings and
objects, capture parts into variables, use `|` for alternatives and `if` guards.
`case _` is the default.

**Q5. Why does `if x == "a" or "b":` always run?**
It's parsed as `(x == "a") or ("b")`. The non-empty string `"b"` is truthy, so the whole
expression is truthy. Correct: `if x == "a" or x == "b":` or `if x in ("a", "b"):`.

**Q6. When should you use `is None` instead of `== None` or `not x`?**
`is None` is the recommended (PEP 8) way: it checks identity with the single `None` object and
can't be fooled by custom `__eq__`. `not x` is wrong when `0` or `""` are valid values,
because they're falsy too.

---

## ✅ Checklist before moving on

- [ ] I can write `if`, `if/else` and `if/elif/else` with correct colons and indentation
- [ ] I know only the first true branch of an `elif` chain runs
- [ ] I put the most specific / highest conditions first
- [ ] I can write nested ifs, and flatten them with `and` when possible
- [ ] I know the falsy values and can use `if text:` / `if not items:`
- [ ] I use `is None` to check for `None`
- [ ] I can combine conditions with `and`, `or`, `not`, `in` and chained comparisons
- [ ] I can write a ternary expression
- [ ] I can use `match` with literals, `|`, capture names, guards, and `case _`
- [ ] I know the `or` trap and the `=` vs `==` mistake
- [ ] I ran `examples.py` and solved `exercises.py`

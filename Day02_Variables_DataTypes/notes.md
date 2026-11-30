# Day 2 — Variables and Data Types

**Date:** Wednesday 2 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Create **variables** and follow the naming rules
- Know the basic data types: `int`, `float`, `str`, `bool` and `None`
- Use `type()` to check the type of a value
- Understand **dynamic typing**
- Convert between types with `int()`, `float()`, `str()`, `bool()`
- Read user input with `input()` — and remember it **always returns a string**
- Use multiple assignment and swapping
- Know the **constants** naming convention
- Get a first look at `id()` and **mutability**

---

## 1. What is a variable?

A **variable** is a **name** that points to a **value** stored in the computer's memory.
You create a variable with the **assignment operator** `=`.

```python
name = "Maria"
age = 28
print(name)
print(age)
# Output:
# Maria
# 28
```

Read `age = 28` as **"age gets the value 28"**, not "age equals 28".
The `=` means "store the value on the right in the name on the left".

> **Analogy:** A variable is like a **label/sticker** you put on a box. The box holds
> the value (28). The sticker says the name (`age`). Later you can move the sticker
> to a different box.

### Changing a variable

A variable can be given a new value at any time. The old value is forgotten.

```python
score = 10
print(score)     # Output: 10
score = 15
print(score)     # Output: 15
score = score + 5
print(score)     # Output: 20
```

`score = score + 5` means: take the current value (15), add 5, store the result back in `score`.

### Using variables makes code easier to change

```python
# Without variables — hard to change
print(4.99 * 3)

# With variables — clear and easy to update
price = 4.99
quantity = 3
total = price * quantity
print("Total:", total)
# Output: Total: 14.97
```

---

## 2. Naming rules

### Rules (must follow — or you get a `SyntaxError`)

1. Use only **letters**, **digits** and **underscore** `_`.
2. Must **not start with a digit**.
3. No spaces, no `-`, no symbols like `$ @ !`.
4. Must not be a **keyword** (a word Python already uses, such as `if`, `for`, `class`, `True`, `None`).
5. Names are **case-sensitive**: `age`, `Age` and `AGE` are three different variables.

| Name | Valid? | Why |
|---|---|---|
| `age` | ✅ | |
| `first_name` | ✅ | |
| `student2` | ✅ | |
| `_hidden` | ✅ | can start with `_` |
| `2student` | ❌ | starts with a digit |
| `first-name` | ❌ | `-` means minus |
| `first name` | ❌ | space |
| `class` | ❌ | keyword |
| `total$` | ❌ | `$` not allowed |

### Conventions (should follow — good style, from PEP 8)

- Use **snake_case** for variables: lowercase words joined by `_` → `total_price`, `user_name`.
- Use **meaningful names**: `price` is better than `p`; `student_count` is better than `x`.
- Avoid names of built-in functions: don't call a variable `print`, `input`, `type`, `str`, `list`, `sum`.

```python
# Bad
a = 1200
b = 12
c = a / b

# Good
yearly_salary = 1200
months = 12
monthly_salary = yearly_salary / months
```

To see all keywords:

```python
import keyword
print(keyword.kwlist)
# Output: ['False', 'None', 'True', 'and', 'as', 'assert', 'async', ...]
```

---

## 3. Basic data types

Every value in Python has a **type**. The type decides what you can do with the value.

| Type | Name | Examples | Used for |
|---|---|---|---|
| `int` | integer | `5`, `-3`, `0`, `1_000_000` | whole numbers: ages, counts |
| `float` | floating point | `3.14`, `-0.5`, `2.0`, `1.5e3` | decimal numbers: prices, weights |
| `str` | string | `"hello"`, `'A'`, `""` | text |
| `bool` | boolean | `True`, `False` | yes/no answers |
| `NoneType` | none | `None` | "no value yet" |

### 3.1 `int` — whole numbers

```python
students = 32
temperature = -4
population = 8_000_000_000   # _ makes big numbers readable
print(population)
# Output: 8000000000
```

Python integers can be **as big as you want** (no overflow):

```python
print(2 ** 100)
# Output: 1267650600228229401496703205376
```

### 3.2 `float` — decimal numbers

```python
price = 19.99
height = 1.75
distance = 1.5e3     # scientific notation: 1.5 × 10³
print(distance)
# Output: 1500.0
```

Any number with a `.` is a float, even `2.0`. Dividing with `/` always gives a float:

```python
print(10 / 2)
# Output: 5.0
```

### 3.3 `str` — text (strings)

A string is text inside quotes. You'll study strings deeply on Day 4.

```python
city = "Tokyo"
letter = 'A'
empty = ""
message = "I'm learning Python"
print(city, letter, message)
# Output: Tokyo A I'm learning Python
```

Watch out: `"25"` (a string) is **not** the same as `25` (an int).

```python
print("25" + "5")    # Output: 255   (joining text)
print(25 + 5)        # Output: 30    (adding numbers)
```

### 3.4 `bool` — True or False

A boolean has only two values: `True` and `False` (capital first letter!).

```python
is_logged_in = True
has_discount = False
print(10 > 3)     # Output: True
print(10 < 3)     # Output: False
```

Booleans are used for decisions (Day 5). Good boolean names start with `is_`, `has_`, `can_`.

### 3.5 `None` — no value

`None` means "nothing" or "no value yet". It is not 0, not `""`, not `False` — it's its own thing.

```python
middle_name = None      # we don't know it yet
print(middle_name)
# Output: None
```

> **Analogy:** `0` is an empty glass. `None` is **no glass at all**.

---

## 4. `type()` — what type is this?

```python
print(type(42))         # Output: <class 'int'>
print(type(3.14))       # Output: <class 'float'>
print(type("hi"))       # Output: <class 'str'>
print(type(True))       # Output: <class 'bool'>
print(type(None))       # Output: <class 'NoneType'>
print(type("42"))       # Output: <class 'str'>   <- quotes make it text!
```

`isinstance()` asks a yes/no question:

```python
age = 30
print(isinstance(age, int))     # Output: True
print(isinstance(age, str))     # Output: False
```

---

## 5. Dynamic typing

In Python you **don't declare** the type of a variable. Python works out the type
from the value. And the same variable can later point to a value of a different type.

```python
x = 10
print(type(x))    # Output: <class 'int'>
x = "ten"
print(type(x))    # Output: <class 'str'>
x = 10.0
print(type(x))    # Output: <class 'float'>
```

In Java or C you must write `int x = 10;` and `x` can only ever hold ints. That's **static typing**.

Python is **dynamically typed** but also **strongly typed**: it won't secretly mix types for you.

```python
print("Age: " + 30)
# TypeError: can only concatenate str (not "int") to str
```

> **Tip:** Even though you *can* change a variable's type, it's usually confusing.
> Keep one variable = one kind of data.

### Type hints (a quick preview)

You can *optionally* write the expected type. Python does **not** check it at run time —
it's documentation for humans and tools (more on Day 24).

```python
age: int = 30
name: str = "Ali"
```

---

## 6. Type conversion (casting)

Sometimes you need to change a value from one type to another.

| Function | Converts to | Example | Result |
|---|---|---|---|
| `int()` | integer | `int("42")` | `42` |
| | | `int(3.99)` | `3` (cuts off, does **not** round) |
| | | `int(True)` | `1` |
| `float()` | float | `float("3.5")` | `3.5` |
| | | `float(7)` | `7.0` |
| `str()` | string | `str(100)` | `"100"` |
| | | `str(2.5)` | `"2.5"` |
| `bool()` | boolean | `bool(0)` | `False` |
| | | `bool("hi")` | `True` |

### 6.1 `int()`

```python
print(int("42") + 8)     # Output: 50
print(int(9.99))         # Output: 9     (the decimal part is removed)
print(int(-9.99))        # Output: -9
print(int(" 7 "))        # Output: 7     (spaces around are OK)
```

These fail with `ValueError`:

```python
int("3.5")     # ValueError: invalid literal for int() with base 10: '3.5'
int("hello")   # ValueError
int("")        # ValueError
```

Fix for `"3.5"`: go through float first → `int(float("3.5"))` → `3`.

### 6.2 `float()`

```python
print(float("19.99"))    # Output: 19.99
print(float(5))          # Output: 5.0
print(float("1e3"))      # Output: 1000.0
```

### 6.3 `str()`

```python
age = 30
print("I am " + str(age) + " years old")
# Output: I am 30 years old
```

(Easier: `print("I am", age, "years old")` or an f-string — see below.)

### 6.4 `bool()` — truthy and falsy

`bool()` returns `False` for "empty" or "zero" values, and `True` for everything else.

```python
print(bool(0))        # False
print(bool(0.0))      # False
print(bool(""))       # False   (empty string)
print(bool(None))     # False
print(bool(5))        # True
print(bool(-1))       # True
print(bool("hello"))  # True
print(bool(" "))      # True    (a space is NOT empty!)
print(bool("False"))  # True    (non-empty text!)
```

You'll use this a lot on Day 5.

### 6.5 Implicit conversion

Python converts automatically only when it's safe, for example `int` + `float` → `float`:

```python
print(3 + 2.5)       # Output: 5.5
print(True + 1)      # Output: 2   (True counts as 1)
```

---

## 7. f-strings — a quick preview

An **f-string** puts variables directly inside text. Put `f` before the quote and
variables inside `{}`. (Full details on Day 4.)

```python
name = "Lena"
age = 22
print(f"My name is {name} and I am {age} years old.")
# Output: My name is Lena and I am 22 years old.
print(f"Next year I will be {age + 1}.")
# Output: Next year I will be 23.
```

No need for `str()` — f-strings convert for you.

---

## 8. `input()` — getting data from the user

`input()` shows a message, waits for the user to type something and press Enter,
then gives back what they typed.

```python
name = input("What is your name? ")
print(f"Hello, {name}!")
# What is your name? Omar        <- user types Omar
# Output: Hello, Omar!
```

### ⚠️ `input()` ALWAYS returns a string

Even if the user types a number:

```python
age = input("Age? ")         # user types 25
print(type(age))             # Output: <class 'str'>
print(age + 1)               # TypeError: can only concatenate str (not "int") to str
```

Convert it first:

```python
age = int(input("Age? "))    # user types 25
print(age + 1)               # Output: 26

price = float(input("Price? "))   # user types 4.50
print(price * 2)                  # Output: 9.0
```

> **Analogy:** `input()` is like a **post box**: everything that arrives is a letter (text).
> If the letter says "25", you still have to read it and turn it into the number 25.

### Real example: a tip calculator

```python
bill = float(input("Bill amount: "))        # user types 60
tip_percent = int(input("Tip %: "))         # user types 15
tip = bill * tip_percent / 100
print(f"Tip: {tip}")                        # Output: Tip: 9.0
print(f"Total: {bill + tip}")               # Output: Total: 69.0
```

> In `examples.py` we use fixed values instead of `input()`, so the file runs without waiting
> for you. Change them to `input(...)` yourself to try it.

---

## 9. Multiple assignment

### 9.1 Several variables in one line

```python
x, y, z = 1, 2, 3
print(x, y, z)
# Output: 1 2 3

name, age, city = "Ana", 30, "Rome"
print(name, age, city)
# Output: Ana 30 Rome
```

The number of names on the left must match the number of values on the right:

```python
a, b = 1, 2, 3   # ValueError: too many values to unpack (expected 2)
```

### 9.2 The same value to several variables

```python
wins = losses = draws = 0
print(wins, losses, draws)
# Output: 0 0 0
```

### 9.3 Swapping two variables

In many languages you need a temporary variable. In Python:

```python
left = "coffee"
right = "tea"
left, right = right, left
print(left, right)
# Output: tea coffee
```

---

## 10. Constants (a convention)

A **constant** is a value that should **never change** while the program runs,
like the number of days in a week or a tax rate.

Python has no real constants. The convention is: write the name in **UPPER_CASE**.
It tells other programmers "please don't change this".

```python
VAT_RATE = 0.20
DAYS_IN_WEEK = 7
MAX_LOGIN_ATTEMPTS = 3

price = 50
print(price * (1 + VAT_RATE))
# Output: 60.0
```

Python *will* let you write `VAT_RATE = 0.5` — the UPPER_CASE is a promise between humans.

---

## 11. `id()` and mutability (introduction)

### 11.1 `id()` — where is the object?

Every value in Python is an **object** stored somewhere in memory. `id()` gives a number
that identifies that object (think of it as its "home address").

```python
a = 500
b = a
print(id(a) == id(b))   # Output: True  -> both names point to the same object
```

When you do `b = a`, Python does **not copy** the value. It puts a second label on the
same object.

```
a ──┐
    ├──► 500
b ──┘
```

### 11.2 Immutable types

`int`, `float`, `str`, `bool` and `None` are **immutable**: the object itself can never be
changed. When you "change" a variable, Python creates a **new object** and moves the label.

```python
x = 10
print(id(x))      # e.g. 140712834567888
x = x + 1
print(id(x))      # a different number -> a NEW object (11)
```

```python
a = "hi"
b = a
a = a + "!"
print(a)   # Output: hi!
print(b)   # Output: hi     <- b still points to the old, unchanged "hi"
```

### 11.3 Mutable types (preview)

Some types **can** be changed in place, for example **lists** (Day 8). With them,
two names pointing to the same object both "see" a change:

```python
cart = ["apple"]
same_cart = cart
cart.append("bread")       # change the object itself
print(same_cart)
# Output: ['apple', 'bread']
```

| Immutable (can't change in place) | Mutable (can change in place) |
|---|---|
| `int`, `float`, `str`, `bool`, `None`, `tuple` | `list`, `dict`, `set` |

Don't worry if this feels abstract now. Remember the idea: **variables are labels, not boxes
that hold copies**. It will matter a lot from Day 8.

---

## ⚠️ Common mistakes

**1. Forgetting that `input()` returns text**

```python
age = input("Age? ")        # "25"
print(age + 1)              # ❌ TypeError
age = int(input("Age? "))
print(age + 1)              # ✅ 26
```

**2. Adding a string and a number**

```python
total = 30
print("Total: " + total)        # ❌ TypeError
print("Total: " + str(total))   # ✅ Total: 30
print(f"Total: {total}")        # ✅ (best)
```

**3. `int()` on a decimal string**

```python
int("4.5")              # ❌ ValueError
int(float("4.5"))       # ✅ 4
```

**4. Expecting `int()` to round**

```python
print(int(7.9))         # 7   (not 8!) — int() cuts off the decimals
print(round(7.9))       # ✅ 8 if you want rounding (Day 3)
```

**5. Bad variable names**

```python
2nd_place = "Ben"       # ❌ SyntaxError (starts with digit)
first-name = "Ana"      # ❌ SyntaxError (minus sign)
second_place = "Ben"    # ✅
first_name = "Ana"      # ✅
```

**6. Overwriting a built-in name**

```python
input = "hello"         # ❌ now input() no longer works!
name = input("Name? ")  # TypeError: 'str' object is not callable
user_text = "hello"     # ✅ use another name
```

**7. Lowercase `true` / `none`**

```python
is_open = true          # ❌ NameError
is_open = True          # ✅
result = none           # ❌ NameError
result = None           # ✅
```

**8. Thinking `bool("False")` is False**

```python
print(bool("False"))    # True! Any non-empty string is True
```

**9. Using a variable before creating it**

```python
print(total)            # ❌ NameError: name 'total' is not defined
total = 0


total = 0               # ✅ create it first...
print(total)            # ...then use it
```

---

## 📋 Cheat sheet

```python
# ---- variables ----
name = "Ana"                 # str
age = 30                     # int
height = 1.68                # float
is_student = True            # bool
nickname = None              # NoneType
big = 1_000_000              # underscores for readability

# ---- check type ----
type(age)                    # <class 'int'>
isinstance(age, int)         # True

# ---- conversion ----
int("42")      # 42          int(3.9)     # 3
float("2.5")   # 2.5         float(3)     # 3.0
str(99)        # "99"        bool(0)      # False
bool("")       # False       bool("0")    # True

# ---- input (always str!) ----
n = int(input("Number: "))
p = float(input("Price: "))

# ---- multiple assignment ----
a, b, c = 1, 2, 3
x = y = 0
a, b = b, a                  # swap

# ---- constants (convention) ----
PI = 3.14159
MAX_USERS = 100

# ---- f-string ----
print(f"{name} is {age}")

# ---- identity ----
id(age)                      # memory identity number
```

| Falsy values | Everything else is truthy |
|---|---|
| `0`, `0.0`, `""`, `None`, `False` | `1`, `-5`, `"0"`, `" "`, `"False"`, `True` |

---

## 💼 Interview questions

**Q1. What does "dynamically typed" mean? Is Python strongly typed too?**
Dynamic typing means the type belongs to the **value**, not to the variable; you don't declare
types and a variable can point to values of different types over time. Python is also
**strongly typed**: it won't silently convert between unrelated types (`"3" + 4` is a `TypeError`).

**Q2. What does `input()` return?**
Always a `str`, even when the user types digits. You must convert it with `int()` or `float()`
to do maths.

**Q3. What is the difference between `None`, `0`, `""` and `False`?**
They are four different values of four different types (`NoneType`, `int`, `str`, `bool`).
All four are **falsy** (`bool()` gives `False`). `None` specifically means "no value / absent".

**Q4. What happens in memory when you write `b = a`?**
No copy is made. `b` becomes a second name (reference) for the same object; `id(a) == id(b)`.
For immutable objects this is safe. For mutable objects (lists, dicts), a change through
one name is visible through the other.

**Q5. What is the difference between mutable and immutable objects? Give examples.**
Immutable objects can't be changed after creation (`int`, `float`, `str`, `bool`, `tuple`,
`None`); "changing" them creates a new object. Mutable objects can be changed in place
(`list`, `dict`, `set`).

**Q6. Does Python have constants?**
Not enforced ones. By convention (PEP 8), names in `UPPER_CASE` are treated as constants and
should not be reassigned.

---

## ✅ Checklist before moving on

- [ ] I can create and update variables
- [ ] I know the naming rules and use snake_case with meaningful names
- [ ] I know the 5 basic types: `int`, `float`, `str`, `bool`, `None`
- [ ] I can check a type with `type()` and `isinstance()`
- [ ] I can explain dynamic typing
- [ ] I can convert with `int()`, `float()`, `str()`, `bool()` and know when `ValueError` happens
- [ ] I know `int()` cuts off decimals (doesn't round)
- [ ] I know `input()` always returns a string
- [ ] I can do multiple assignment and swap two variables in one line
- [ ] I write constants in UPPER_CASE
- [ ] I understand that variables are labels pointing to objects (`id()`)
- [ ] I ran `examples.py` and solved `exercises.py`

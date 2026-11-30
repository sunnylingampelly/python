# Day 3 — Operators and Expressions

**Date:** Thursday 3 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Use all **arithmetic** operators, including `//`, `%` and `**`
- Know the **order of operations** (precedence)
- Use **assignment** operators like `+=` and `*=`
- Compare values with **comparison** operators
- Combine conditions with `and`, `or`, `not` and understand **short-circuit**
- Use **identity** (`is`) and **membership** (`in`) operators
- Understand why `0.1 + 0.2` is not `0.3`
- Use `round()`, `abs()`, `divmod()`, `min()`, `max()`
- Use the `math` module

---

## 1. What is an operator and an expression?

An **operator** is a symbol that does something with values: `+`, `-`, `>`, `and` ...
The values it works on are called **operands**.

An **expression** is any piece of code that produces a value:

```python
3 + 4          # expression -> 7
price * 2      # expression
age >= 18      # expression -> True or False
```

> **Analogy:** Operands are ingredients, operators are kitchen actions (mix, cut, heat),
> and an expression is a small recipe that gives you one dish (a value).

---

## 2. Arithmetic operators

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | addition | `7 + 2` | `9` |
| `-` | subtraction | `7 - 2` | `5` |
| `*` | multiplication | `7 * 2` | `14` |
| `/` | division (true) | `7 / 2` | `3.5` |
| `//` | floor division | `7 // 2` | `3` |
| `%` | modulo (remainder) | `7 % 2` | `1` |
| `**` | power (exponent) | `7 ** 2` | `49` |
| `-x` | negation | `-7` | `-7` |

### 2.1 `/` always gives a float

```python
print(10 / 2)     # Output: 5.0
print(7 / 2)      # Output: 3.5
```

### 2.2 `//` floor division — "how many whole times does it fit?"

```python
print(17 // 5)    # Output: 3
print(17.0 // 5)  # Output: 3.0   (float in -> float out)
```

> **Analogy:** You have 17 sweets and 5 children. Each child gets `17 // 5 = 3` sweets.

**Careful with negatives:** `//` rounds **down** (towards minus infinity), not towards zero.

```python
print(-17 // 5)   # Output: -4   (not -3!)
```

### 2.3 `%` modulo — "what is left over?"

```python
print(17 % 5)     # Output: 2     (17 = 5*3 + 2)
print(10 % 2)     # Output: 0
print(7 % 10)     # Output: 7
```

With 17 sweets and 5 children, `17 % 5 = 2` sweets are left over.

Very useful tricks with `%`:

```python
print(14 % 2 == 0)   # Output: True   -> 14 is even
print(15 % 2 == 0)   # Output: False  -> 15 is odd
print(1234 % 10)     # Output: 4      -> last digit of a number
print(1234 // 10)    # Output: 123    -> remove the last digit
print(25 % 5 == 0)   # Output: True   -> 25 is divisible by 5
```

Real example — minutes to hours:

```python
total_minutes = 135
hours = total_minutes // 60
minutes = total_minutes % 60
print(f"{hours}h {minutes}min")
# Output: 2h 15min
```

### 2.4 `**` power

```python
print(2 ** 3)      # Output: 8
print(10 ** 6)     # Output: 1000000
print(9 ** 0.5)    # Output: 3.0     (square root!)
print(2 ** -1)     # Output: 0.5
```

### 2.5 Arithmetic with strings

Some operators also work with strings:

```python
print("ab" + "cd")   # Output: abcd     (join)
print("ha" * 3)      # Output: hahaha   (repeat)
print("-" * 10)      # Output: ----------
```

### 2.6 Mixing int and float

If one operand is a float, the result is a float:

```python
print(3 + 2.0)       # Output: 5.0
print(4 * 2.5)       # Output: 10.0
```

---

## 3. Operator precedence (order of operations)

Like in school maths: some operators are done **first**.

| Priority | Operators | Meaning |
|---|---|---|
| 1 (highest) | `( )` | brackets |
| 2 | `**` | power |
| 3 | `-x`, `+x` | negative / positive sign |
| 4 | `*`, `/`, `//`, `%` | multiply, divide |
| 5 | `+`, `-` | add, subtract |
| 6 | `==`, `!=`, `<`, `>`, `<=`, `>=`, `is`, `in` | comparisons |
| 7 | `not` | |
| 8 | `and` | |
| 9 (lowest) | `or` | |

Operators with the same priority go **left to right** — except `**`, which goes **right to left**.

```python
print(2 + 3 * 4)       # Output: 14   (* first)
print((2 + 3) * 4)     # Output: 20   (brackets first)
print(10 - 4 - 3)      # Output: 3    (left to right: (10-4)-3)
print(2 ** 3 ** 2)     # Output: 512  (right to left: 2 ** 9)
print(-3 ** 2)         # Output: -9   (** before the minus sign!)
print((-3) ** 2)       # Output: 9
print(100 / 10 * 2)    # Output: 20.0 (left to right)
```

> **Tip:** When in doubt, **use brackets**. They make your code clearer even when they are
> not needed. "Explicit is better than implicit."

Real example — average of 3 scores:

```python
a, b, c = 80, 90, 70
wrong = a + b + c / 3      # 80 + 90 + 23.33... = 193.33
right = (a + b + c) / 3    # 80.0
print(wrong, right)
# Output: 193.33333333333334 80.0
```

---

## 4. Assignment operators

Shortcuts for "update a variable using its own value":

| Operator | Same as |
|---|---|
| `x += 3` | `x = x + 3` |
| `x -= 3` | `x = x - 3` |
| `x *= 3` | `x = x * 3` |
| `x /= 3` | `x = x / 3` |
| `x //= 3` | `x = x // 3` |
| `x %= 3` | `x = x % 3` |
| `x **= 3` | `x = x ** 3` |

```python
balance = 100
balance += 50     # deposit
balance -= 30     # withdraw
balance *= 2      # doubled by a promotion
print(balance)
# Output: 240
```

```python
message = "Hello"
message += " World"
print(message)
# Output: Hello World
```

Note: Python has **no** `x++` or `x--`. Use `x += 1`.

### The walrus operator `:=` (preview)

`:=` assigns a value **inside** an expression. You'll find it useful with loops (Day 6):

```python
print(total := 5 + 5)   # assigns AND uses the value
print(total)
# Output:
# 10
# 10
```

---

## 5. Comparison operators

Comparisons always give a **bool**: `True` or `False`.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | equal to | `5 == 5` | `True` |
| `!=` | not equal to | `5 != 3` | `True` |
| `>` | greater than | `5 > 3` | `True` |
| `<` | less than | `5 < 3` | `False` |
| `>=` | greater or equal | `5 >= 5` | `True` |
| `<=` | less or equal | `4 <= 3` | `False` |

```python
age = 17
print(age >= 18)        # Output: False
print(age == 17)        # Output: True
print(3 == 3.0)         # Output: True   (same value)
print("5" == 5)         # Output: False  (str vs int)
```

⚠️ `=` assigns. `==` compares. Don't mix them up!

### Chained comparisons

Python lets you chain comparisons like in maths:

```python
temperature = 22
print(18 <= temperature <= 25)    # Output: True  (comfortable)
# same as: 18 <= temperature and temperature <= 25
```

### Comparing strings

Strings are compared **letter by letter** using their character codes
("alphabetical", but **uppercase comes before lowercase**):

```python
print("apple" < "banana")   # Output: True
print("Zebra" < "apple")    # Output: True   ('Z' = 90, 'a' = 97)
print("apple" == "Apple")   # Output: False  (case matters)
print(ord("A"), ord("a"))   # Output: 65 97
```

---

## 6. Logical operators: `and`, `or`, `not`

Used to combine conditions.

| Operator | Result is True when... |
|---|---|
| `a and b` | **both** are true |
| `a or b` | **at least one** is true |
| `not a` | `a` is false |

Truth table:

| a | b | `a and b` | `a or b` | `not a` |
|---|---|---|---|---|
| True | True | True | True | False |
| True | False | False | True | False |
| False | True | False | True | True |
| False | False | False | False | True |

Real examples:

```python
age = 25
has_ticket = True
print(age >= 18 and has_ticket)       # Output: True  -> can enter the concert

is_weekend = False
is_holiday = True
print(is_weekend or is_holiday)       # Output: True  -> no work today!

is_raining = False
print(not is_raining)                 # Output: True  -> go for a walk
```

> **Analogy:** `and` is a strict bouncer — you need **ID and ticket**.
> `or` is a relaxed one — **ID or ticket** is enough.

### 6.1 Short-circuit evaluation

Python stops checking as soon as it knows the answer:

- `and`: if the left side is false, the result **must** be false → the right side is **not checked**.
- `or`: if the left side is true, the result **must** be true → the right side is **not checked**.

```python
x = 0
print(x != 0 and 10 / x > 1)   # Output: False   (10 / x never runs -> no ZeroDivisionError)
print(True or 10 / 0)          # Output: True    (10 / 0 never runs)
```

This is used to write **safe checks**: put the "guard" condition first.

### 6.2 `and` / `or` return one of the operands

Surprise: `and` and `or` don't always return `True`/`False`. They return **one of the values**:

- `a or b` → returns `a` if `a` is truthy, otherwise `b`
- `a and b` → returns `a` if `a` is falsy, otherwise `b`

```python
print("" or "Guest")        # Output: Guest
print("Ana" or "Guest")     # Output: Ana
print(0 and 5)              # Output: 0
print(3 and 5)              # Output: 5
```

Common use — a default value:

```python
user_name = ""                     # user left it empty
display = user_name or "Guest"
print(display)
# Output: Guest
```

---

## 7. Identity operators: `is`, `is not`

`is` checks if two names point to the **same object** (same `id()`), not just equal values.

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b)    # Output: True   (same values)
print(a is b)    # Output: False  (two different objects)
print(a is c)    # Output: True   (same object)
```

> **Analogy:** Two identical red cars are `==` (equal), but they are not the **same** car.
> `is` asks "is this literally the same car?"

**Rule:** use `is` only to compare with `None` (and `True`/`False` singletons).
Use `==` for comparing values.

```python
result = None
print(result is None)        # Output: True   ✅ correct way
print(result is not None)    # Output: False
```

⚠️ Don't use `is` with numbers or strings — it may *seem* to work for small values
(Python reuses some small objects) but it's not reliable.

---

## 8. Membership operators: `in`, `not in`

`in` checks if a value is **inside** a collection (string, list, ...):

```python
print("a" in "banana")            # Output: True
print("cat" in "concatenate")     # Output: True
print("z" not in "banana")        # Output: True

fruits = ["apple", "mango", "kiwi"]
print("mango" in fruits)          # Output: True
print("grape" in fruits)          # Output: False
```

Real example:

```python
email = "ana@example.com"
print("@" in email)               # Output: True -> looks like an e-mail
```

---

## 9. The float precision gotcha: `0.1 + 0.2`

```python
print(0.1 + 0.2)          # Output: 0.30000000000000004
print(0.1 + 0.2 == 0.3)   # Output: False   😱
```

**Why?** Computers store numbers in **binary** (base 2). Some simple decimal numbers like
0.1 cannot be stored exactly in binary, just like 1/3 cannot be written exactly in decimal
(0.3333...). So there is a tiny error.

This is **not a Python bug** — it happens in almost every language (JavaScript, Java, C...).

How to handle it:

```python
# 1. Round before comparing / showing
print(round(0.1 + 0.2, 2))              # Output: 0.3

# 2. Compare with a small tolerance
import math
print(math.isclose(0.1 + 0.2, 0.3))     # Output: True

# 3. For money, work in cents (ints)
price_cents = 10 + 20
print(price_cents / 100)                # Output: 0.3

# 4. Or use the decimal module (exact decimal maths)
from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2"))  # Output: 0.3
```

---

## 10. Useful built-in number functions

### 10.1 `round(number, digits)`

```python
print(round(3.14159, 2))   # Output: 3.14
print(round(3.7))          # Output: 4
print(round(1234.5, -2))   # Output: 1200.0  (to the nearest hundred)
```

⚠️ **Banker's rounding:** when a number is exactly halfway (`.5`), Python rounds to the
**nearest even** number:

```python
print(round(2.5))   # Output: 2   (not 3!)
print(round(3.5))   # Output: 4
print(round(0.5))   # Output: 0
```

This reduces bias when you round many numbers. If you need "always round .5 up" for
money, use the `decimal` module.

### 10.2 `abs()` — absolute value (distance from zero)

```python
print(abs(-7))       # Output: 7
print(abs(7))        # Output: 7
print(abs(-2.5))     # Output: 2.5

# Real use: difference between two temperatures
print(abs(12 - 19))  # Output: 7
```

### 10.3 `divmod(a, b)` — `//` and `%` together

```python
print(divmod(17, 5))          # Output: (3, 2)
hours, minutes = divmod(135, 60)
print(hours, minutes)         # Output: 2 15
```

### 10.4 `min()`, `max()`, `pow()`

```python
print(min(4, 9, 1))       # Output: 1
print(max(4, 9, 1))       # Output: 9
print(pow(2, 10))         # Output: 1024
print(pow(2, 10, 1000))   # Output: 24   ((2**10) % 1000)
```

---

## 11. The `math` module

A **module** is a file of ready-made tools. Load it with `import`, then use
`math.something`.

```python
import math

print(math.pi)              # Output: 3.141592653589793
print(math.e)               # Output: 2.718281828459045
print(math.sqrt(16))        # Output: 4.0    square root
print(math.floor(3.7))      # Output: 3      round down
print(math.ceil(3.2))       # Output: 4      round up
print(math.trunc(-3.7))     # Output: -3     cut off decimals
print(math.pow(2, 3))       # Output: 8.0    (always float)
print(math.factorial(5))    # Output: 120    5*4*3*2*1
print(math.gcd(12, 18))     # Output: 6      greatest common divisor
print(math.hypot(3, 4))     # Output: 5.0    hypotenuse
print(math.isclose(0.1 + 0.2, 0.3))   # Output: True
print(math.inf > 10**100)   # Output: True   infinity
```

Real example — how many boxes do I need?

```python
import math
items = 53
box_size = 10
print(math.ceil(items / box_size))   # Output: 6  (5 full boxes + 1 more)
```

Real example — area of a round pizza:

```python
import math
diameter = 30            # cm
radius = diameter / 2
area = math.pi * radius ** 2
print(round(area, 1))    # Output: 706.9
```

You can also import only what you need:

```python
from math import sqrt, pi
print(sqrt(25), pi)
# Output: 5.0 3.141592653589793
```

---

## ⚠️ Common mistakes

**1. Using `=` instead of `==`**

```python
if age = 18:        # ❌ SyntaxError
if age == 18:       # ✅
```

**2. Forgetting precedence**

```python
average = 80 + 90 + 70 / 3      # ❌ 193.33...
average = (80 + 90 + 70) / 3    # ✅ 80.0
```

**3. Expecting `/` to give an int**

```python
pages = 10 / 2           # 5.0 (float)
pages = 10 // 2          # ✅ 5 (int) if you want whole numbers
```

**4. Comparing floats with `==`**

```python
print(0.1 + 0.2 == 0.3)                # ❌ False
print(math.isclose(0.1 + 0.2, 0.3))    # ✅ True
```

**5. Using `is` to compare values**

```python
if name is "Ana":        # ❌ SyntaxWarning, unreliable
if name == "Ana":        # ✅
if result is None:       # ✅ `is` is right for None
```

**6. `-x ** 2` surprise**

```python
print(-3 ** 2)           # -9  (** happens before the minus)
print((-3) ** 2)         # ✅ 9
```

**7. Writing `x++`**

```python
count++                  # ❌ SyntaxError
count += 1               # ✅
```

**8. Writing conditions like English**

```python
color = "blue"
print(color == "red" or "green")      # ❌ prints 'green' (always truthy!)
print(color == "red" or color == "green")   # ✅ False
print(color in ("red", "green"))      # ✅ False (cleaner)
```

**9. Forgetting to import math**

```python
print(math.sqrt(9))      # ❌ NameError: name 'math' is not defined
import math
print(math.sqrt(9))      # ✅ 3.0
```

---

## 📋 Cheat sheet

```python
# Arithmetic
7 + 2   # 9        7 - 2   # 5        7 * 2   # 14
7 / 2   # 3.5      7 // 2  # 3        7 % 2   # 1       7 ** 2  # 49

# Precedence:  ()  >  **  >  -x  >  * / // %  >  + -  >  comparisons  >  not  >  and  >  or

# Assignment
x += 1;  x -= 1;  x *= 2;  x /= 2;  x //= 2;  x %= 2;  x **= 2

# Comparison -> bool
==  !=  >  <  >=  <=          18 <= age <= 65   (chained)

# Logical
a and b    a or b    not a    (short-circuit!)
name or "Guest"               # default value

# Identity & membership
x is None      x is not None
"a" in "cat"   "z" not in "cat"

# Built-ins
round(3.146, 2)  # 3.15     round(2.5) # 2 (banker's)
abs(-5)          # 5        divmod(17, 5) # (3, 2)
min(3, 1, 2)     # 1        max(3, 1, 2)  # 3       pow(2, 3) # 8

# math
import math
math.pi  math.sqrt(x)  math.floor(x)  math.ceil(x)
math.factorial(n)  math.gcd(a, b)  math.isclose(a, b)

# Useful patterns
n % 2 == 0          # even?
n % 10              # last digit
n // 10             # drop last digit
h, m = divmod(total_minutes, 60)
```

---

## 💼 Interview questions

**Q1. What is the difference between `/`, `//` and `%`?**
`/` is true division and always returns a float (`7 / 2 = 3.5`). `//` is floor division; it
rounds down to the nearest whole number (`7 // 2 = 3`, `-7 // 2 = -4`). `%` gives the
remainder (`7 % 2 = 1`). Together: `a == (a // b) * b + a % b`.

**Q2. What is the difference between `==` and `is`?**
`==` compares **values** (equality). `is` compares **identity** — whether both names refer to
the same object in memory. Use `is` for `None` checks, `==` for everything else.

**Q3. Why does `0.1 + 0.2 != 0.3` in Python?**
Floats are stored in binary (IEEE 754). Numbers like 0.1 have no exact binary form, so small
rounding errors appear. Use `math.isclose()`, `round()`, integers (cents) or `decimal.Decimal`.

**Q4. What is short-circuit evaluation?**
`and` stops at the first falsy operand, `or` stops at the first truthy operand; the rest is not
evaluated. It's used for safe checks like `x != 0 and 10 / x > 2`. Also, `and`/`or` return
one of the operands, not necessarily a bool (`"" or "default"` → `"default"`).

**Q5. What does `round(2.5)` return and why?**
`2`. Python uses "round half to even" (banker's rounding) to reduce bias. `round(3.5)` → `4`.

**Q6. What is the result of `2 ** 3 ** 2`?**
`512`, because `**` is right-associative: `2 ** (3 ** 2) = 2 ** 9`.

---

## ✅ Checklist before moving on

- [ ] I know all 7 arithmetic operators and what `//`, `%`, `**` do
- [ ] I can use `%` to check even/odd and get the last digit
- [ ] I know the precedence order and use brackets to be clear
- [ ] I use `+=`, `-=` etc. and know there is no `++`
- [ ] I can use all comparison operators and chained comparisons
- [ ] I understand `and`, `or`, `not`, and short-circuit evaluation
- [ ] I know `x or "default"` returns a value
- [ ] I know when to use `is` (only `None`) and when to use `==`
- [ ] I can use `in` / `not in`
- [ ] I can explain why `0.1 + 0.2 != 0.3` and how to handle it
- [ ] I know `round()` uses banker's rounding
- [ ] I can use `abs()`, `divmod()`, `min()`, `max()` and the `math` module
- [ ] I ran `examples.py` and solved `exercises.py`

# Day 17 — Exceptions, Custom Exceptions and Logging

**Date:** Thursday 17 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Understand what an **exception** is and **read a traceback** calmly
- Use `try / except / else / finally`
- Catch **specific** exceptions, and several at once
- Know the **exception hierarchy** (why `except Exception` catches so much)
- Use `raise` to signal errors, and **re-raise** them
- Create simple **custom exception** classes
- Meet **exception groups** and `except*` (briefly)
- Use `assert` correctly
- Understand **EAFP vs LBYL**
- Use the **`logging`** module instead of `print` for real programs

---

## 1. What is an exception?

An **exception** is Python's way of saying "something went wrong, and I can't continue this line".

```python
print(10 / 0)
# ZeroDivisionError: division by zero

int("abc")
# ValueError: invalid literal for int() with base 10: 'abc'

[1, 2, 3][10]
# IndexError: list index out of range

{"a": 1}["b"]
# KeyError: 'b'

"5" + 5
# TypeError: can only concatenate str (not "int") to str

open("missing.txt")
# FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```

If nobody **handles** an exception, the program stops and prints a **traceback**.

**Analogy:** An exception is like a fire alarm. When something goes wrong, the alarm rings and goes
up through the building (from the function where it happened, to the function that called it, and
so on). If someone on any floor handles it (`except`), life continues. If nobody does, the whole
building is evacuated (the program crashes).

### Errors vs exceptions

- **Syntax errors** happen before the program runs (missing `:`, wrong indentation). You must fix
  the code — you can't catch them.
- **Exceptions** happen while the program runs. You can catch and handle them.

---

## 2. Reading a traceback

```python
def get_price(prices, item):
    return prices[item]

def total_cost(cart):
    prices = {"apple": 0.5, "bread": 2.0}
    return sum(get_price(prices, item) for item in cart)

print(total_cost(["apple", "milk"]))
```

Output:
```
Traceback (most recent call last):
  File "shop.py", line 8, in <module>
    print(total_cost(["apple", "milk"]))
          ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "shop.py", line 6, in total_cost
    return sum(get_price(prices, item) for item in cart)
  File "shop.py", line 6, in <genexpr>
    return sum(get_price(prices, item) for item in cart)
               ~~~~~~~~~^^^^^^^^^^^^^^
  File "shop.py", line 2, in get_price
    return prices[item]
           ~~~~~~^^^^^^
KeyError: 'milk'
```

How to read it:
1. **Start at the bottom.** The last line tells you the **type** (`KeyError`) and the **message** (`'milk'`).
2. **Look just above it** for where it happened: `line 2, in get_price`, the code `prices[item]`.
3. **Read upwards** to see how you got there: `<module>` called `total_cost`, whose generator
   expression (`<genexpr>`) called `get_price`.
   "Most recent call last" means the deepest call is at the bottom.
4. The `~~~^^^` marks point at the exact part of the line.

Here the fix is: "milk" isn't in the price list.

---

## 3. `try` and `except`

```python
try:
    age = int("abc")          # risky code
    print("This line is skipped")
except ValueError:
    print("That is not a number!")
print("Program continues")
# That is not a number!
# Program continues
```

When an exception happens inside `try`, Python **jumps** to the matching `except`. The rest of the
`try` block is skipped.

### Getting the error object with `as`

```python
try:
    int("abc")
except ValueError as error:
    print("Problem:", error)
    print("Type:", type(error).__name__)
# Problem: invalid literal for int() with base 10: 'abc'
# Type: ValueError
```

### A real-world example: safe number input

```python
def ask_int(prompt):
    while True:
        text = input(prompt)
        try:
            return int(text)
        except ValueError:
            print("Please type a whole number.")
```

Compare with Day 14, where we used `text.isdigit()`. `try/except` also handles `-5` and `" 7 "`.

---

## 4. Catching specific exceptions & multiple excepts

**Always catch the specific exception you expect.**

```python
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None
    except TypeError:
        print("Both values must be numbers")
        return None

safe_divide(10, 0)      # Cannot divide by zero
safe_divide(10, "2")    # Both values must be numbers
```

Several exceptions with the **same** handling → use a tuple:

```python
try:
    value = int(data["age"])
except (KeyError, ValueError) as error:
    print("Bad or missing age:", error)
```

Python checks the `except` blocks **from top to bottom** and uses the **first** one that matches.
So put **specific** exceptions first and general ones last.

### ❌ The bare `except:`

```python
try:
    do_something()
except:              # ❌ catches EVERYTHING, even Ctrl+C and typos in your code
    pass             # ❌ and hides the problem silently
```

This hides bugs. If you really need a "catch-all", use `except Exception as e:` and at least log it.

---

## 5. `else` and `finally`

```python
try:
    number = int("42")
except ValueError:
    print("Not a number")
else:
    print("Success! Number is", number)   # runs only if NO exception happened
finally:
    print("This ALWAYS runs")             # runs no matter what
# Success! Number is 42
# This ALWAYS runs
```

| Block | When does it run? |
|---|---|
| `try` | Always (until an exception happens) |
| `except` | Only if a matching exception happened |
| `else` | Only if **no** exception happened |
| `finally` | **Always** — even after `return` or an unhandled exception |

**Why `else`?** Keep the `try` block small — only the risky line. Code that should run after success
goes in `else`, so you don't accidentally catch exceptions from it.

**Why `finally`?** For **clean-up**: closing a connection, saving a file, printing "done". (For files,
`with` already does the clean-up for you.)

```python
def process():
    print("Connecting...")
    try:
        return 10 / 0
    finally:
        print("Disconnecting...")   # runs even though the exception goes up
```

---

## 6. The exception hierarchy

Exceptions are organised like a **family tree**. Catching a parent also catches all its children.

```
BaseException
├── SystemExit              (sys.exit())
├── KeyboardInterrupt       (Ctrl+C)
└── Exception               ← almost everything you deal with
    ├── ArithmeticError
    │   └── ZeroDivisionError
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    ├── ValueError
    ├── TypeError
    ├── NameError
    ├── AttributeError
    └── OSError
        ├── FileNotFoundError
        ├── FileExistsError
        └── PermissionError
```

```python
try:
    [1, 2][5]
except LookupError as e:        # parent of IndexError and KeyError
    print("Lookup failed:", type(e).__name__)
# Lookup failed: IndexError
```

- `except Exception` catches all "normal" errors but **not** `KeyboardInterrupt` or `SystemExit`
  (good — the user can still stop the program with Ctrl+C).
- Never catch `BaseException` unless you really know why.

---

## 7. `raise` — signalling an error yourself

Your functions should **raise** an exception when they get bad input, instead of printing and
returning something strange.

```python
def set_age(age):
    if not isinstance(age, int):
        raise TypeError("age must be an integer")
    if age < 0 or age > 150:
        raise ValueError(f"age must be 0-150, got {age}")
    return age

try:
    set_age(-5)
except ValueError as e:
    print("Error:", e)
# Error: age must be 0-150, got -5
```

Choose the right built-in type:
- `ValueError` — right type, wrong value (`-5` for an age)
- `TypeError` — wrong type (`"abc"` for an age)
- `KeyError` / `IndexError` — something not found
- `FileNotFoundError` — missing file

### Re-raising

Sometimes you want to **do something** (like log) and then let the error continue up:

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Logging the problem...")
    raise                 # re-raise the SAME exception, with the original traceback
```

### Raising a different exception (chaining with `from`)

```python
def load_config(text):
    try:
        return int(text)
    except ValueError as e:
        raise RuntimeError("Config is broken") from e   # keeps the original as the "cause"
```

The traceback will show both errors: "The above exception was the direct cause of the following
exception".

---

## 8. Custom exceptions

For your own programs, you can create your own exception types. This uses the `class` keyword —
**don't worry about classes yet; tomorrow (Day 18) is all about them.** For now, just copy this
pattern:

```python
class InsufficientFundsError(Exception):
    """Raised when a withdrawal is bigger than the balance."""
    pass
```

That's it! `(Exception)` means "this is a kind of `Exception`", so it fits into the family tree.

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise InsufficientFundsError(f"Balance {balance}, tried to withdraw {amount}")
    return balance - amount

try:
    withdraw(100, 500)
except InsufficientFundsError as e:
    print("Sorry:", e)
# Sorry: Balance 100, tried to withdraw 500
```

### A family of your own exceptions

```python
class BankError(Exception):
    """Base class for all bank errors."""

class InsufficientFundsError(BankError):
    pass

class AccountLockedError(BankError):
    pass

try:
    raise AccountLockedError("Too many wrong PINs")
except BankError as e:                 # catches ALL bank errors
    print(type(e).__name__, "-", e)
# AccountLockedError - Too many wrong PINs
```

(A docstring alone is enough for the class body — `pass` is optional when there is a docstring.)

**Why custom exceptions?** The name explains the problem (`InsufficientFundsError` is clearer than
`ValueError`), and callers can catch exactly your errors.

---

## 9. Exception groups and `except*` (brief)

Since Python 3.11, you can raise **several exceptions at once** with `ExceptionGroup`. This is
useful when many tasks run and several can fail (e.g. validating many fields, or concurrent code
— Day 29).

```python
errors = [ValueError("bad age"), TypeError("name must be text"), ValueError("bad email")]
try:
    raise ExceptionGroup("Form has errors", errors)
except* ValueError as group:
    print("Value problems:", [str(e) for e in group.exceptions])
except* TypeError as group:
    print("Type problems:", [str(e) for e in group.exceptions])
# Value problems: ['bad age', 'bad email']
# Type problems: ['name must be text']
```

With `except*`, **each** matching clause runs (not just the first one). You won't need this often as
a beginner — just recognise it when you see it.

---

## 10. `assert`

`assert condition, "message"` checks something that **must** be true. If it's false, Python raises
`AssertionError`.

```python
def average(numbers):
    assert len(numbers) > 0, "numbers must not be empty"
    return sum(numbers) / len(numbers)

average([])   # AssertionError: numbers must not be empty
```

⚠️ **Important:** asserts can be **turned off** (running `python -O script.py` removes them). So:
- ✅ Use `assert` for **internal checks** while developing and in **tests** (Day 24): "this should never happen".
- ❌ Don't use `assert` to validate **user input** or data from files/APIs. Use `if ...: raise ValueError(...)`.

---

## 11. EAFP vs LBYL

Two styles of dealing with possible problems:

**LBYL — "Look Before You Leap"**: check first.
```python
if "age" in person and person["age"].isdigit():
    age = int(person["age"])
else:
    age = 0
```

**EAFP — "Easier to Ask Forgiveness than Permission"**: just try it, handle the failure.
```python
try:
    age = int(person["age"])
except (KeyError, ValueError):
    age = 0
```

Python code usually prefers **EAFP**:
- It's often shorter and clearer.
- It avoids "race conditions": with files, the file could be deleted *between* your `exists()`
  check and your `open()`.
- It covers cases you forgot to check (e.g. `isdigit()` fails for `"-5"`).

LBYL is fine when the check is simple and failure is common (e.g. `if key in d`), or when you can use
a tool like `dict.get(key, default)`.

---

## 12. Logging

`print()` is fine for learning, but real programs use the **`logging`** module:
- Messages have a **level** (how serious they are).
- You can turn debug messages on/off **without deleting code**.
- You can send messages to a **file** with timestamps.

### Levels (from least to most serious)

| Level | Number | Use for |
|---|---|---|
| `DEBUG` | 10 | Detailed info for finding bugs |
| `INFO` | 20 | Normal events ("User logged in") |
| `WARNING` | 30 | Something unexpected, but the program works ("Disk almost full") — **default level** |
| `ERROR` | 40 | Something failed ("Could not save file") |
| `CRITICAL` | 50 | The program may not continue |

Only messages **at or above** the configured level are shown.

### Basic use

```python
import logging

logging.basicConfig(level=logging.INFO)
logging.debug("Not shown (DEBUG < INFO)")
logging.info("Program started")
logging.warning("Low memory")
logging.error("Could not connect")
# INFO:root:Program started
# WARNING:root:Low memory
# ERROR:root:Could not connect
```

### Format and file

```python
logging.basicConfig(
    filename="app.log",            # write to a file instead of the screen
    encoding="utf-8",
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
```

`app.log` then contains:
```
2026-12-17 10:15:02 | INFO     | root | Program started
2026-12-17 10:15:03 | ERROR    | root | Could not connect
```

Useful format fields: `%(asctime)s` (time), `%(levelname)s`, `%(name)s` (logger name),
`%(message)s`, `%(funcName)s`, `%(lineno)d`.

⚠️ `basicConfig` works **only once** — the first call configures logging; later calls are ignored
(unless you pass `force=True`). Call it at the start of your program.

### Named loggers (best practice)

```python
logger = logging.getLogger(__name__)    # one logger per module
logger.info("Processing order %s", 1234)   # %s formatting: done only if the message is shown
```

### Logging exceptions

```python
try:
    10 / 0
except ZeroDivisionError:
    logger.exception("Calculation failed")   # ERROR level + the full traceback
```

### print vs logging

| `print` | `logging` |
|---|---|
| Output for the **user** | Messages for the **developer / admin** |
| Always shown | Filter by level |
| No time, no level | Time, level, module, line |
| Screen only | Screen, file, or both |

---

## ⚠️ Common mistakes

**1. Bare `except:` with `pass`** — hides all errors, even bugs.
```python
except: pass                        # ❌
except ValueError: print("...")     # ✅ specific and visible
```

**2. Too much code in `try`**
```python
try:                                # ❌ which line failed?
    data = load()
    age = int(data["age"])
    save(age)
except ValueError: ...

try:                                # ✅ only the risky line
    age = int(data["age"])
except ValueError: ...
else:
    save(age)
```

**3. Wrong order of excepts** — the general one first catches everything:
```python
except Exception: ...        # ❌ this runs first...
except ValueError: ...       # ...so this never runs
```

**4. `raise ValueError` vs `return "error"`** — returning an error string means the caller might
use it as real data. Raise an exception instead.

**5. Using `assert` for input validation** — it disappears with `python -O`.

**6. Forgetting that `basicConfig` only works once** — your second call with a new format does
nothing.

**7. Catching an exception and losing the information**
```python
except ValueError:
    raise RuntimeError("failed")          # ❌ original error hidden
except ValueError as e:
    raise RuntimeError("failed") from e   # ✅ original kept as the cause
```

---

## 📋 Cheat sheet

```python
try:
    risky()
except (KeyError, ValueError) as e:   # specific, several at once
    handle(e)
except Exception as e:                # general catch-all - last!
    logger.exception("Unexpected")
else:
    on_success()                      # only if no exception
finally:
    cleanup()                         # always

raise ValueError("message")           # signal an error
raise                                 # re-raise inside except
raise NewError("msg") from e          # chain

class MyError(Exception):             # custom exception
    pass

assert x > 0, "x must be positive"    # internal check only

except* ValueError as group:          # exception groups (3.11+)
    group.exceptions

import logging
logging.basicConfig(level=logging.INFO, filename="app.log", encoding="utf-8",
                    format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)
logger.debug / info / warning / error / critical / exception
```

---

## 💼 Interview questions

**Q1. What is the difference between `except`, `else` and `finally`?**
`except` runs when a matching exception happens. `else` runs only when the `try` block finished
**without** an exception. `finally` always runs, used for clean-up.

**Q2. Why is a bare `except:` considered bad practice?**
It catches everything, including `KeyboardInterrupt`, `SystemExit` and programming mistakes like
`NameError`, so bugs are hidden and the program can't even be stopped with Ctrl+C. Catch specific
exceptions, or at most `Exception`, and log it.

**Q3. What is the difference between EAFP and LBYL?**
LBYL checks conditions before acting (`if key in d`). EAFP tries the action and handles the exception
(`try: d[key] except KeyError`). Python generally prefers EAFP; it's cleaner and avoids race
conditions.

**Q4. How do you create a custom exception and why?**
Make a class that inherits from `Exception`: `class PaymentError(Exception): pass`. Custom exceptions
give clear names to problems in your domain and let callers catch exactly those errors. A base
class for your project's errors lets callers catch all of them at once.

**Q5. When should you use `assert`?**
For internal sanity checks and tests — things that should never be false if the code is correct.
Not for validating user input, because asserts are removed with `python -O`.

**Q6. Why use `logging` instead of `print`?**
Logging has severity levels you can filter, adds timestamps and context, can write to files, and can
be configured in one place without changing the code that logs.

---

## ✅ Checklist before moving on

- [ ] I can read a traceback from the bottom up
- [ ] I can use `try / except / else / finally` and know when each part runs
- [ ] I catch specific exceptions, and know why a bare `except:` is bad
- [ ] I understand the hierarchy (`LookupError` catches `KeyError` and `IndexError`)
- [ ] I can `raise` exceptions, re-raise them, and chain with `from`
- [ ] I can create a custom exception class (and a small family of them)
- [ ] I know what `except*` is for
- [ ] I know when to use `assert` and when not to
- [ ] I can explain EAFP vs LBYL
- [ ] I can set up `logging` with a level, a format, and a log file

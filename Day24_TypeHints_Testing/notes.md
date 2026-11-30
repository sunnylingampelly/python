# Day 24 — Type Hints, Testing (unittest & pytest), Debugging

**Date:** Thursday 24 Dec 2026 · **Time:** ~2.5–3 hours

## 🎯 Today's goals

By the end of today you will be able to:

- Add **type hints** to variables, functions and classes (`list[int]`, `X | None`, `Callable`, aliases, generics)
- Explain what **mypy** does and why type hints help
- Explain **why** we write automated tests
- Write and run tests with **`unittest`** (`TestCase`, assert methods, `setUp`/`tearDown`)
- Write and run tests with **`pytest`** (plain `assert`, fixtures, `parametrize`, `pytest.raises`)
- Follow a mini **test-driven development (TDD)** cycle
- **Debug** like a professional: read tracebacks, print debugging, `breakpoint()`/`pdb`, the VS Code debugger

📁 Files today:

| File | What it is |
|---|---|
| `notes.md` | this file |
| `examples.py` | demos of type hints, tests run from code, TDD, tracebacks |
| `exercises.py` / `solutions.py` | practice |
| `calculator.py` | a small module we test |
| `test_calculator_unittest.py` | tests with `unittest` (standard library — always works) |
| `test_calculator_pytest.py` | the same tests in `pytest` style (needs `pip install pytest`) |

---

## Part A — Type hints

## 1. What are type hints?

Type hints are **labels** that say what type a variable, parameter or return value should be.

```python
def greet(name: str, times: int = 1) -> str:
    return ("Hello " + name + "! ") * times

age: int = 30
price: float = 9.99
is_open: bool = True
```

🏷️ **Analogy:** Labels on kitchen jars: "SUGAR", "SALT". The label doesn't stop you from putting salt in the sugar jar — but it makes mistakes much easier to notice.

🔑 **Important:** Python **does not check** type hints when the program runs!

```python
print(greet(5))   # TypeError? No! Python ignores the hint... the error only comes
                  # from "Hello " + 5 inside the function.
```

So why use them?
1. **Your editor** (VS Code + Pylance) shows errors with red lines and gives better autocomplete.
2. **Tools like mypy** check the whole project before you run it.
3. They are **documentation** that never gets out of date.
4. Most professional Python code today uses them — and interviewers expect you to read them.

## 2. Basic and collection types

```python
name: str = "Ana"
count: int = 3
ratio: float = 0.5
active: bool = False
nothing: None = None

# Collections (Python 3.9+: use the built-in names directly)
scores: list[int] = [90, 85, 77]
point: tuple[float, float] = (1.5, 2.0)
row: tuple[int, ...] = (1, 2, 3, 4)      # any length, all ints
tags: set[str] = {"python", "code"}
ages: dict[str, int] = {"Ana": 30, "Bo": 25}
matrix: list[list[int]] = [[1, 2], [3, 4]]
```

> 💡 In old code you will see `from typing import List, Dict` and `List[int]`. Since Python 3.9 you can just write `list[int]`.

## 3. Optional values and unions: `X | None`

When a value can be **one type or another**, use `|` (Python 3.10+):

```python
def find_user(user_id: int) -> str | None:     # returns a name OR None
    users = {1: "Ana", 2: "Bo"}
    return users.get(user_id)

def to_number(value: int | float | str) -> float:
    return float(value)
```

Older equivalent forms you will see:

```python
from typing import Optional, Union
def find_user(user_id: int) -> Optional[str]: ...    # same as str | None
def to_number(value: Union[int, float, str]) -> float: ...
```

## 4. `Callable` — functions as parameters

```python
from collections.abc import Callable

def apply_twice(func: Callable[[int], int], value: int) -> int:
    return func(func(value))

print(apply_twice(lambda x: x * 3, 2))    # 18
```

`Callable[[int, str], bool]` = "a function that takes an `int` and a `str` and returns a `bool`".

## 5. Type aliases

Give a long type a short name:

```python
# Python 3.12+ (recommended): the 'type' statement
type Point = tuple[float, float]
type Matrix = list[list[float]]

def distance(a: Point, b: Point) -> float:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5

# Older style (3.10+)
from typing import TypeAlias
Vector: TypeAlias = list[float]
```

## 6. Classes, `Any`, and generics (briefly)

```python
from dataclasses import dataclass
from typing import Any

@dataclass
class Book:
    title: str
    pages: int
    tags: list[str]

def longest(books: list[Book]) -> Book:       # your own classes are types too
    return max(books, key=lambda b: b.pages)

def log(value: Any) -> None:                  # Any = "anything, don't check"
    print(value)
```

**Generics** let a function or class work with "some type T" and keep the connection between input and output:

```python
def first[T](items: list[T]) -> T:            # Python 3.12+ syntax
    return items[0]

n = first([1, 2, 3])        # editor knows n is int
s = first(["a", "b"])       # editor knows s is str

class Box[T]:
    def __init__(self, item: T) -> None:
        self.item = item
    def get(self) -> T:
        return self.item
```

(Older code uses `T = TypeVar("T")` from `typing` for the same thing.)

## 7. mypy — the type checker

**mypy** reads your code and reports type mistakes **without running it**. It's a separate tool:

```powershell
pip install mypy
mypy my_program.py
```

Example:

```python
def double(n: int) -> int:
    return n * 2

double("5")
```

```
my_program.py:4: error: Argument 1 to "double" has incompatible type "str"; expected "int"  [arg-type]
Found 1 error in 1 file (checked 1 source file)
```

You don't need mypy installed for this course. VS Code's **Pylance** extension already shows many of these errors as you type. (Settings → search "type checking mode" → set to `basic` or `standard`.)

---

## Part B — Testing

## 8. Why write tests?

A **test** is code that checks that other code works.

```python
assert add(2, 3) == 5      # if False -> AssertionError
```

🚗 **Analogy:** A car factory tests every car's brakes before it leaves. They don't wait for the customer to discover the problem on the highway.

Why it matters:
- **Catch bugs early** — cheap to fix now, expensive in production.
- **Change code without fear** (refactoring): if the tests still pass, you didn't break anything.
- **Documentation**: tests show how the code is supposed to be used.
- **Professional requirement**: almost every company expects tests. Interviewers often ask "how would you test this?"

Types of tests:
- **Unit test** — tests one small piece (one function / class) in isolation. ← today
- **Integration test** — tests several parts working together (e.g. code + database).
- **End-to-end test** — tests the whole application like a user would.

### A good test follows "Arrange – Act – Assert"

```python
def test_withdraw():
    account = BankAccount(100)     # Arrange: prepare
    account.withdraw(30)           # Act: do the thing
    assert account.balance == 70   # Assert: check the result
```

## 9. `unittest` (standard library)

`unittest` is built into Python — no installation needed.

```python
import unittest
from calculator import add, divide

class TestCalculator(unittest.TestCase):      # 1. inherit from TestCase

    def test_add(self):                       # 2. method names start with "test"
        self.assertEqual(add(2, 3), 5)        # 3. use assert methods

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)

if __name__ == "__main__":
    unittest.main()
```

### Most-used assert methods

| Method | Checks |
|---|---|
| `assertEqual(a, b)` / `assertNotEqual` | `a == b` / `a != b` |
| `assertTrue(x)` / `assertFalse(x)` | `bool(x)` is True / False |
| `assertIs(a, b)` / `assertIsNone(x)` | `a is b` / `x is None` |
| `assertIn(a, b)` / `assertNotIn` | `a in b` |
| `assertIsInstance(obj, cls)` | `isinstance(obj, cls)` |
| `assertAlmostEqual(a, b)` | floats equal to 7 decimal places |
| `assertGreater(a, b)`, `assertLess` | `a > b`, `a < b` |
| `assertRaises(Error)` | code inside `with` raises `Error` |

Why not plain `assert`? The methods give **clear messages** when they fail, like `AssertionError: 6 != 5`.

### `setUp` and `tearDown`

```python
class TestCalculatorHistory(unittest.TestCase):
    def setUp(self):              # runs BEFORE each test
        self.calc = Calculator()

    def tearDown(self):           # runs AFTER each test
        self.calc.clear()

    def test_starts_empty(self):
        self.assertEqual(self.calc.history, [])
```

Each test gets a **fresh** object, so tests don't affect each other. Tests must be **independent** — they may run in any order.

### Running unittest tests

```powershell
cd c:\python\30-days-python\Day24_TypeHints_Testing
python -m unittest                                 # discover all test_*.py files
python -m unittest -v                              # verbose: show each test name
python -m unittest test_calculator_unittest        # one file (no .py)
python -m unittest test_calculator_unittest.TestBasicOperations.test_add   # one test
```

Output:
```
.........s.....
----------------------------------------------------------------------
Ran 15 tests in 0.005s

OK (skipped=1)
```
Each `.` = passed, `F` = failed, `E` = error (crash), `s` = skipped.

## 10. `pytest` (the most popular test tool)

pytest is **not** in the standard library. Install it (ideally in a virtual environment):

```powershell
pip install pytest
```

pytest tests are **just functions with plain `assert`** — less code, very readable:

```python
import pytest
from calculator import add, divide

def test_add():
    assert add(2, 3) == 5

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError, match="divide by zero"):
        divide(1, 0)
```

When an assert fails, pytest shows the **values** in detail:
```
>       assert add(2, 2) == 5
E       assert 4 == 5
E        +  where 4 = add(2, 2)
```

### Running pytest

```powershell
python -m pytest                     # find and run all test_*.py files (also unittest ones!)
python -m pytest -v                  # verbose
python -m pytest -k divide           # only tests whose name contains "divide"
python -m pytest -x                  # stop at the first failure
python -m pytest test_calculator_pytest.py::test_add    # one test
```

### `parametrize` — one test, many inputs

```python
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (-1, 1, 0),
    (0, 0, 0),
])
def test_add_many(a, b, expected):
    assert add(a, b) == expected
```
pytest runs this as **3 separate tests**.

### Fixtures — reusable setup

A **fixture** is a function that prepares something for tests. A test asks for it by **using its name as a parameter**:

```python
@pytest.fixture
def calc():
    c = Calculator()
    yield c          # give it to the test
    c.clear()        # cleanup after the test (optional)

def test_history(calc):            # pytest sees "calc" and calls the fixture
    calc.calculate("1 + 1")
    assert calc.last() == "1 + 1 = 2"
```

Useful built-in fixtures: `tmp_path` (a temporary folder as a `Path`), `capsys` (capture `print` output), `monkeypatch` (temporarily replace things).

### unittest vs pytest

| | unittest | pytest |
|---|---|---|
| Install | built in | `pip install pytest` |
| Style | classes + `self.assertEqual` | functions + plain `assert` |
| Setup | `setUp` / `tearDown` | fixtures |
| Many inputs | `subTest` | `@pytest.mark.parametrize` |
| Popularity | common in older code / stdlib | most popular in new projects |

pytest can also run unittest tests, so you can mix them.

## 11. Test-driven development (TDD) — mini walkthrough

TDD = write the **test first**, then the code. The cycle is **Red → Green → Refactor**:

1. 🔴 **Red** — write a test for the feature. Run it. It **fails** (the feature doesn't exist yet).
2. 🟢 **Green** — write the **simplest** code that makes the test pass.
3. 🔵 **Refactor** — clean up the code. Tests must stay green.

Let's build `is_palindrome(text)`:

**Step 1 — Red**
```python
def test_simple_palindrome():
    assert is_palindrome("level") is True
# NameError: name 'is_palindrome' is not defined   -> RED
```

**Step 2 — Green**
```python
def is_palindrome(text):
    return text == text[::-1]
# test passes -> GREEN
```

**Step 3 — Add the next test (Red again)**
```python
def test_ignores_case_and_spaces():
    assert is_palindrome("Never odd or even") is True
# AssertionError -> RED
```

**Step 4 — Green**
```python
def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]
```

**Step 5 — Refactor + more cases** (punctuation, empty string...)
```python
def is_palindrome(text: str) -> bool:
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]
```

Run all tests after each change. The tests are your **safety net**. `examples.py` section 8 runs this TDD cycle for you.

---

## Part C — Debugging

## 12. Reading a traceback

When a program crashes, Python prints a **traceback**. Read it **from the bottom up**:

```
Traceback (most recent call last):
  File "shop.py", line 12, in <module>
    print(total_price(cart))
          ~~~~~~~~~~~^^^^^^
  File "shop.py", line 7, in total_price
    total += item["price"] * item["qty"]
                             ~~~~^^^^^^^
KeyError: 'qty'
```

1. **Last line** = the error type and message: `KeyError: 'qty'` → a dict has no key `"qty"`.
2. **Line above** = where it happened: `shop.py`, line 7, in function `total_price`. The `~~~^^^` marks show the exact part.
3. **Lines above that** = how we got there (the "call stack"): line 12 called `total_price`.

💡 The bug is usually in **your** file nearest the bottom. Ignore lines from library files at first.

Common errors and what they usually mean:

| Error | Usual cause |
|---|---|
| `NameError` | typo in a variable name, or used before defined |
| `TypeError` | wrong type (`"5" + 1`), wrong number of arguments, `None` used as a value |
| `AttributeError` | object doesn't have that method (often it's `None`!) |
| `KeyError` / `IndexError` | missing dict key / list index too big |
| `ValueError` | right type, bad value (`int("abc")`) |
| `ZeroDivisionError` | dividing by 0 |
| `ModuleNotFoundError` | package not installed, or wrong venv active |

## 13. Print debugging

The simplest technique: print values to see what's happening.

```python
def total_price(cart):
    total = 0
    for item in cart:
        print(f"DEBUG {item=} {total=}")     # f-string with = shows name AND value
        total += item["price"] * item["qty"]
    return total
# DEBUG item={'price': 2.5, 'qty': 2} total=0
```

✅ Quick and easy. ❌ You must remember to remove the prints. For bigger programs, use `logging.debug(...)` (Day 17) — you can turn it off with one setting.

## 14. `breakpoint()` and pdb

Put `breakpoint()` in your code. When Python reaches it, the program **pauses** and opens **pdb**, the Python debugger, in the terminal:

```python
def total_price(cart):
    total = 0
    for item in cart:
        breakpoint()            # program stops here
        total += item["price"] * item["qty"]
    return total
```

```
> shop.py(5)total_price()
-> total += item["price"] * item["qty"]
(Pdb) p item
{'price': 2.5, 'qty': 2}
(Pdb) n
(Pdb) p total
5.0
(Pdb) c
```

Most useful pdb commands:

| Command | Meaning |
|---|---|
| `p expr` | print a value (`p total`, `p item["qty"]`) |
| `pp expr` | pretty-print (big dicts/lists) |
| `n` (next) | run the current line, stop at the next one (**step over**) |
| `s` (step) | go **into** the function called on this line |
| `c` (continue) | run until the next breakpoint |
| `l` (list) | show code around the current line |
| `w` (where) | show the call stack |
| `b 12` | set a breakpoint at line 12 |
| `q` (quit) | stop debugging and exit |

You can also run a whole script under pdb: `python -m pdb shop.py`.

⚠️ Remove `breakpoint()` before you commit your code!

## 15. The VS Code debugger (the most comfortable way)

1. Open your `.py` file in VS Code.
2. **Set a breakpoint:** click in the left margin, next to a line number → a **red dot** appears.
3. Press **F5** (or Run → Start Debugging) → choose **"Python File"** (or "Python Debugger: Current File").
4. The program runs and **stops** at the red dot. The line is highlighted in yellow.
5. Look at the **VARIABLES** panel on the left: all local and global variables with their values.
6. Use the toolbar at the top:

| Button | Key | Meaning |
|---|---|---|
| ▶ Continue | F5 | run to the next breakpoint |
| ⤼ Step Over | F10 | run this line, don't go inside functions |
| ⤓ Step Into | F11 | go inside the function on this line |
| ⤒ Step Out | Shift+F11 | finish the current function, go back to the caller |
| ⟲ Restart | Ctrl+Shift+F5 | start again |
| ■ Stop | Shift+F5 | stop debugging |

7. **WATCH panel:** click `+` and type an expression (e.g. `total * 2` or `len(cart)`). It updates at every step.
8. **CALL STACK panel:** shows which function called which.
9. **DEBUG CONSOLE:** type any Python expression while paused to test ideas.
10. **Conditional breakpoint:** right-click the red dot → *Edit Breakpoint* → expression like `i == 500`. It only stops when the condition is true — great for loops!

💡 You can also debug tests: open the **Testing** panel (flask icon) in VS Code, configure unittest or pytest, and click the debug icon next to a test.

### A debugging strategy

1. **Reproduce** the bug reliably (find the input that breaks it).
2. **Read** the traceback from the bottom.
3. **Form a guess** ("I think `item` has no `qty` key").
4. **Check** it with print/breakpoint.
5. **Fix**, then **write a test** for the bug so it never comes back.

🦆 **Rubber duck debugging:** explain your code line by line to a rubber duck (or a friend). Very often you find the bug while explaining!

---

## ⚠️ Common mistakes

**1. Thinking type hints are checked at runtime** — they're not. Use mypy/Pylance.

**2. Mutable `list` hint confused with value**
```python
# ❌ this is a type hint WITHOUT a value; 'names' does not exist yet
names: list[str]
# ✅
names: list[str] = []
```

**3. Test method names not starting with `test`** — unittest and pytest silently **skip** them.
```python
def check_add(self): ...     # ❌ never runs
def test_add(self): ...      # ✅
```

**4. Comparing floats with `==`**
```python
assert 0.1 + 0.2 == 0.3                      # ❌ fails!
self.assertAlmostEqual(0.1 + 0.2, 0.3)       # ✅ unittest
assert 0.1 + 0.2 == pytest.approx(0.3)       # ✅ pytest
```

**5. Tests that depend on each other** — test B uses data created in test A. Use `setUp` or fixtures instead.

**6. Naming your file `unittest.py` or `pytest.py`** — this hides the real module (`import unittest` imports *your* file!).

**7. Calling the function instead of passing it to `assertRaises`**
```python
self.assertRaises(ZeroDivisionError, divide(1, 0))   # ❌ crashes before assertRaises runs
self.assertRaises(ZeroDivisionError, divide, 1, 0)   # ✅
with self.assertRaises(ZeroDivisionError):           # ✅ (clearer)
    divide(1, 0)
```

**8. Leaving `breakpoint()` or debug prints in the final code.**

---

## 📋 Cheat sheet

```python
# ---- Type hints ----
x: int = 5
def f(a: str, b: list[int], c: dict[str, float] | None = None) -> bool: ...
from collections.abc import Callable;  handler: Callable[[int], str]
type UserId = int                         # alias (3.12+)
def first[T](items: list[T]) -> T: ...    # generic (3.12+)

# ---- unittest ----
import unittest
class TestX(unittest.TestCase):
    def setUp(self): ...
    def tearDown(self): ...
    def test_something(self):
        self.assertEqual(a, b); self.assertTrue(x); self.assertIn(a, b)
        with self.assertRaises(ValueError): ...
# python -m unittest -v

# ---- pytest ----
import pytest
def test_x(): assert f(1) == 2
with pytest.raises(ValueError, match="text"): ...
@pytest.mark.parametrize("a, expected", [(1, 2), (2, 4)])
@pytest.fixture
def thing(): yield Thing()
# python -m pytest -v  /  -k name  /  -x

# ---- Debugging ----
print(f"{var=}")
breakpoint()        # pdb: p, pp, n, s, c, l, w, b, q
# VS Code: red dot, F5, F10 over, F11 into, Shift+F11 out, Watch panel
```

---

## 💼 Interview questions

**Q1. Does Python enforce type hints?**
A: No. Type hints are ignored at runtime (they are stored in `__annotations__`). They are checked by external tools like mypy or Pylance, and they help editors and readers.

**Q2. What is the difference between `Optional[str]` and `str | None`?**
A: Nothing — they mean the same: the value is a `str` or `None`. `str | None` is the modern syntax (Python 3.10+).

**Q3. What is the difference between unit tests and integration tests?**
A: Unit tests check one small piece (a function or class) in isolation, are fast and many. Integration tests check that several components work together (e.g. code with a real database or API).

**Q4. What are fixtures in pytest?**
A: Functions decorated with `@pytest.fixture` that provide setup data/objects to tests. A test requests a fixture by naming it as a parameter. Code after `yield` in a fixture runs as teardown. They replace `setUp`/`tearDown` and are reusable and composable.

**Q5. What is TDD?**
A: Test-driven development: write a failing test first (red), write the minimum code to pass it (green), then improve the code while keeping tests green (refactor). It leads to testable design and good test coverage.

**Q6. How do you test that a function raises an exception?**
A: unittest: `with self.assertRaises(ValueError): func()`. pytest: `with pytest.raises(ValueError, match="message"): func()`.

**Q7. How do you debug a Python program?**
A: Read the traceback from the bottom; reproduce the bug; use print/logging to inspect values; use `breakpoint()` (pdb) or an IDE debugger with breakpoints, step over/into and watch expressions; after fixing, add a test that covers the bug.

**Q8. What is `parametrize` used for?**
A: To run the same test function with many sets of inputs and expected outputs, so each case is reported as a separate test without copy-pasting code.

---

## ✅ Checklist before moving on

- [ ] I can add type hints with `list[int]`, `dict[str, int]`, `X | None`, `Callable` and a `type` alias
- [ ] I can explain what mypy does (and that Python ignores hints at runtime)
- [ ] I ran `python -m unittest -v` in this folder and saw all tests pass
- [ ] I can write a `TestCase` with `setUp` and at least 4 different assert methods
- [ ] I understand plain-assert pytest tests, fixtures, `parametrize` and `pytest.raises` (and I ran them if pytest is installed)
- [ ] I did one Red → Green → Refactor cycle myself
- [ ] I can read a traceback from the bottom up
- [ ] I used `breakpoint()` once and tried `p`, `n`, `s`, `c`, `q`
- [ ] I set a breakpoint in VS Code, pressed F5 and used Step Over / Step Into / Watch

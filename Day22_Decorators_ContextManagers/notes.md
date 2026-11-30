# Day 22 — Decorators and Context Managers

**Date:** Tuesday 22 Dec 2026 · **Time:** ~2.5–3 hours

## 🎯 Today's goals

By the end of today you will be able to:

- Explain why functions are **objects** and how that makes decorators possible
- Write a decorator **step by step**, and fix its metadata with `functools.wraps`
- Write **decorators with arguments** (`@retry(times=3)`) and **stack** several decorators
- Build practical decorators: **timer, logger, retry, cache, login_required**
- Write a **class-based decorator**
- Understand how `with` works: `__enter__` / `__exit__`
- Write context managers with a class **and** with `@contextlib.contextmanager`
- Use built-in helpers like `contextlib.suppress`

Decorators and context managers are **very common in interviews** and in real frameworks (Flask, Django, FastAPI, pytest all use them).

---

## 1. Recap: functions are objects

In Python a function is a normal **object**, like a number or a list. You can:

```python
def shout(text):
    return text.upper() + "!"

yell = shout                 # 1. give it another name (no parentheses!)
print(yell("hi"))            # HI!

def apply(func, value):      # 2. pass it to another function
    return func(value)
print(apply(shout, "hey"))   # HEY!

def make_greeter(greeting):  # 3. create and return a function from a function
    def greet(name):
        return f"{greeting}, {name}"
    return greet

hello = make_greeter("Hello")
print(hello("Ana"))          # Hello, Ana

print(shout.__name__)        # shout   <- functions have attributes too
```

### Recap: closures

In the last example, `greet` **remembers** `greeting` even after `make_greeter` has finished. A function that remembers variables from the place where it was created is a **closure**. Decorators are built on closures.

---

## 2. What is a decorator?

A **decorator** is a function that **takes a function and returns a new function** that adds some extra behaviour — **without changing the original code**.

🎁 **Analogy:** Gift wrapping. The gift (your function) stays the same, but now it has a nice wrapper around it. When someone opens it, they first see the wrapper, then the gift.

### Step 1 — a function that wraps another function

```python
def say_hello():
    print("Hello!")

def announce(func):
    def wrapper():
        print("Before the call")
        func()                     # call the original
        print("After the call")
    return wrapper                 # return the NEW function

say_hello = announce(say_hello)    # replace the original with the wrapped one
say_hello()
# Before the call
# Hello!
# After the call
```

### Step 2 — the `@` syntax (syntactic sugar)

```python
@announce              # exactly the same as: say_hello = announce(say_hello)
def say_hello():
    print("Hello!")
```

### Step 3 — handle any arguments and the return value

The wrapper must accept **any** arguments and **return** the result, otherwise it breaks the original function:

```python
def announce(func):
    def wrapper(*args, **kwargs):          # accept anything
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)     # pass everything on
        print(f"{func.__name__} returned {result}")
        return result                      # don't lose the return value!
    return wrapper

@announce
def add(a, b):
    return a + b

total = add(2, 3)
# Calling add
# add returned 5
print(total)   # 5
```

### Step 4 — `functools.wraps`

There is a hidden problem: the wrapped function **forgets its name and docstring**.

```python
@announce
def add(a, b):
    """Add two numbers."""
    return a + b

print(add.__name__)   # wrapper   <- wrong!
print(add.__doc__)    # None      <- lost!
```

Fix it with `@functools.wraps(func)`, which copies the name, docstring, etc. to the wrapper:

```python
import functools

def announce(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@announce
def add(a, b):
    """Add two numbers."""
    return a + b

print(add.__name__)   # add
print(add.__doc__)    # Add two numbers.
```

✅ **Always use `@functools.wraps`.** Debuggers, logging, documentation tools and testing frameworks need the real name.

### 📐 The decorator template (memorise this!)

```python
import functools

def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # code BEFORE
        result = func(*args, **kwargs)
        # code AFTER
        return result
    return wrapper
```

---

## 3. Practical decorators

### ⏱️ Timer

```python
import time, functools

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))

slow_sum(1_000_000)    # slow_sum took 0.0153s   (your number will differ)
```

### 📝 Logger

```python
def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        arg_text = ", ".join([repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()])
        print(f"-> {func.__name__}({arg_text})")
        result = func(*args, **kwargs)
        print(f"<- {func.__name__} returned {result!r}")
        return result
    return wrapper

@log_calls
def greet(name, punctuation="!"):
    return f"Hi {name}{punctuation}"

greet("Ana", punctuation="?")
# -> greet('Ana', punctuation='?')
# <- greet returned 'Hi Ana?'
```

### 💾 Cache / memoize

Remember results so the function is not computed twice for the same input:

```python
def memoize(func):
    cache = {}                              # lives in the closure
    @functools.wraps(func)
    def wrapper(n):
        if n not in cache:
            cache[n] = func(n)
        return cache[n]
    return wrapper

@memoize
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(80))   # 23416728348467685  (instantly; without the cache it would take ages)
```

> 💡 The standard library already has this: `@functools.lru_cache(maxsize=None)` or `@functools.cache`. More on Day 23.

### 🔐 login_required (simulation)

Web frameworks use decorators to protect pages:

```python
current_user = {"name": "ana", "logged_in": False}

def login_required(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user["logged_in"]:
            raise PermissionError(f"Login required to use {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@login_required
def view_profile():
    return f"Profile of {current_user['name']}"

try:
    view_profile()
except PermissionError as e:
    print(e)                 # Login required to use view_profile
current_user["logged_in"] = True
print(view_profile())        # Profile of ana
```

---

## 4. Decorators with arguments

What if you want `@retry(times=3)` or `@repeat(3)`? You need **one more layer**: a function that takes the arguments and **returns a decorator**.

```python
def repeat(times):                     # layer 1: takes the arguments
    def decorator(func):               # layer 2: takes the function
        @functools.wraps(func)
        def wrapper(*args, **kwargs):  # layer 3: runs on each call
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)                  # repeat(3) returns decorator -> decorator(say)
def say(word):
    print(word)

say("hi")
# hi
# hi
# hi
```

🧅 **Analogy:** Russian dolls — three functions inside each other. `@repeat(3)` first **calls** `repeat(3)`, and the result is the real decorator.

### 🔁 Retry — a very practical example

```python
import random

def retry(times=3, exceptions=(Exception,), delay=0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"Attempt {attempt} failed: {e}")
                    if attempt == times:
                        raise              # give up: re-raise the last error
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(times=4, exceptions=(ConnectionError,))
def unstable_download():
    if random.random() < 0.7:
        raise ConnectionError("network down")
    return "data"
```

This is how real code handles flaky networks or databases.

---

## 5. Stacking decorators

You can put several decorators on one function. They are applied **from the bottom up** (the one closest to the function wraps first), and run **from the top down** when called.

```python
def bold(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return "<b>" + func(*args, **kwargs) + "</b>"
    return wrapper

def italic(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return "<i>" + func(*args, **kwargs) + "</i>"
    return wrapper

@bold
@italic
def text():
    return "hello"

print(text())    # <b><i>hello</i></b>
# Same as: text = bold(italic(text))
```

Order matters! `@timer` on top of `@retry` measures **all** attempts; `@retry` on top of `@timer` times **each** attempt.

---

## 6. Class-based decorators

A decorator can also be a **class**: `__init__` receives the function and `__call__` runs on each call. Useful when you want to keep **state** in attributes.

```python
class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)   # like @wraps, for classes
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        print(f"Call {self.calls} of {self.func.__name__}")
        return self.func(*args, **kwargs)

@CountCalls
def ping():
    return "pong"

ping()          # Call 1 of ping
ping()          # Call 2 of ping
print(ping.calls)   # 2
```

---

## 7. Built-in decorators recap

| Decorator | From | What it does |
|---|---|---|
| `@property` | built-in | method → attribute-like getter (Day 20) |
| `@x.setter` | built-in | setter for a property |
| `@classmethod` | built-in | method receives the class (`cls`) |
| `@staticmethod` | built-in | method receives nothing automatically |
| `@abstractmethod` | `abc` | child classes must implement it (Day 19) |
| `@dataclass` | `dataclasses` | generates `__init__`, `__repr__`, `__eq__` (Day 20) |
| `@functools.wraps` | `functools` | copies metadata to a wrapper |
| `@functools.lru_cache` / `@functools.cache` | `functools` | memoization (Day 23) |
| `@functools.total_ordering` | `functools` | fills in missing comparison methods (Day 23) |
| `@contextlib.contextmanager` | `contextlib` | generator → context manager (below) |

Notice: a decorator can also decorate a **class** (`@dataclass`). It receives the class and returns it (changed).

---

## 8. Context managers: the `with` statement

You already use `with open(...)`. A **context manager** is an object that does **setup** when you enter a `with` block and **cleanup** when you leave it — **even if an error happens**.

🚪 **Analogy:** A hotel room key card. When you enter, the lights turn on (setup). When you leave and take the card out, the lights turn off automatically (cleanup). You can't forget.

```python
with open("file.txt", "w", encoding="utf-8") as f:
    f.write("hi")
# file is closed here, guaranteed
```

Common context managers: files, `threading.Lock()`, database connections, `decimal.localcontext()`, `unittest.mock.patch`, `tempfile.TemporaryDirectory()`.

### How it works: `__enter__` and `__exit__`

```python
class Announce:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"Entering {self.name}")
        return self                   # this value goes into "as x"

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"Leaving {self.name}")
        if exc_type:
            print(f"  An error happened: {exc_value}")
        return False                  # False/None = let the error continue

with Announce("block A") as a:
    print("Inside", a.name)
# Entering block A
# Inside block A
# Leaving block A
```

`__exit__` receives information about an exception (or three `None`s). If it returns `True`, the exception is **swallowed** (suppressed). Usually you return `False`/`None`.

```python
try:
    with Announce("block B"):
        1 / 0
except ZeroDivisionError:
    print("Error still reached us")
# Entering block B
# Leaving block B
#   An error happened: division by zero
# Error still reached us
```

### A practical class-based context manager: Timer

```python
class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    def __exit__(self, *exc):
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.4f}s")
        return False

with Timer() as t:
    sum(range(1_000_000))
# Elapsed: 0.0150s
print(t.elapsed > 0)   # True — you can still use t after the block
```

---

## 9. `@contextlib.contextmanager` — the easy way

Writing a class every time is long. With `@contextmanager` you write a **generator** with **one `yield`**:

- code **before** `yield` = `__enter__` (setup)
- the **yielded value** = what goes into `as`
- code **after** `yield` = `__exit__` (cleanup) — put it in `finally` so it runs even on errors

```python
from contextlib import contextmanager

@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        yield                                  # the with-block runs here
    finally:
        print(f"{label}: {time.perf_counter() - start:.4f}s")

with timer("Sorting"):
    sorted(range(1_000_000, 0, -1))
# Sorting: 0.0300s
```

### Temporarily change directory

```python
import os
from pathlib import Path

@contextmanager
def change_dir(path):
    old = Path.cwd()
    os.chdir(path)
    try:
        yield Path(path)
    finally:
        os.chdir(old)          # always go back

with change_dir(Path.home()):
    print("Now in:", Path.cwd())
print("Back in:", Path.cwd())
```

> 💡 Python 3.11+ has this built in: `contextlib.chdir(path)`.

### Temporary directory (built-in)

```python
import tempfile
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp) / "test.txt"
    p.write_text("hello")
    print(p.exists())     # True
print(p.exists())         # False — the folder was deleted automatically
```

### `contextlib.suppress` — ignore a specific error

```python
from contextlib import suppress

# Instead of:
try:
    os.remove("does_not_exist.txt")
except FileNotFoundError:
    pass

# Write:
with suppress(FileNotFoundError):
    os.remove("does_not_exist.txt")
```

### Several context managers in one `with`

```python
with open("in.txt", encoding="utf-8") as src, open("out.txt", "w", encoding="utf-8") as dst:
    dst.write(src.read())

# Python 3.10+: you can use parentheses over several lines
with (
    open("in.txt", encoding="utf-8") as src,
    open("out.txt", "w", encoding="utf-8") as dst,
):
    ...
```

---

## ⚠️ Common mistakes

**1. Calling the function in the decorator line**
```python
# ❌ passes the RESULT of say_hello(), not the function
say_hello = announce(say_hello())
# ✅
say_hello = announce(say_hello)
```

**2. Forgetting to return the result in the wrapper**
```python
# ❌ the decorated function now always returns None
def wrapper(*args, **kwargs):
    func(*args, **kwargs)
# ✅
def wrapper(*args, **kwargs):
    return func(*args, **kwargs)
```

**3. Forgetting `return wrapper`** — then the decorator returns `None` and calling the function gives `TypeError: 'NoneType' object is not callable`.

**4. Forgetting `@functools.wraps`** — the function's `__name__` becomes `wrapper`.

**5. Using a decorator with arguments without parentheses**
```python
# ❌ repeat receives the function as 'times'
@repeat
def say(): ...
# ✅
@repeat(3)
def say(): ...
```

**6. `@contextmanager` without `try/finally`** — if the block raises an error, the cleanup after `yield` is **skipped**.

**7. Yielding more than once in a `@contextmanager`** → `RuntimeError: generator didn't stop`.

**8. Returning `True` from `__exit__` by accident** — this silently hides all errors in the block.

---

## 📋 Cheat sheet

```python
import functools, time
from contextlib import contextmanager, suppress

# Simple decorator
def deco(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        ...before...
        result = func(*args, **kwargs)
        ...after...
        return result
    return wrapper

# Decorator with arguments
def deco_args(n):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return decorator

@deco_args(3)        # deco_args(3)(func)
@deco                # applied first (bottom-up)
def f(): ...

# Class-based decorator
class Deco:
    def __init__(self, func):
        functools.update_wrapper(self, func); self.func = func
    def __call__(self, *a, **kw):
        return self.func(*a, **kw)

# Context manager (class)
class CM:
    def __enter__(self): return self
    def __exit__(self, exc_type, exc, tb): return False

# Context manager (generator)
@contextmanager
def cm():
    # setup
    try:
        yield value
    finally:
        # cleanup
        ...

with suppress(FileNotFoundError): ...
```

---

## 💼 Interview questions

**Q1. What is a decorator?**
A: A callable that takes a function (or class) and returns a new one that adds behaviour, without changing the original source. `@deco` above `def f` is shorthand for `f = deco(f)`. It relies on functions being first-class objects and on closures.

**Q2. Why use `functools.wraps`?**
A: The wrapper function replaces the original, so without `wraps` the function's `__name__`, `__doc__`, and other metadata point to `wrapper`. `wraps` copies them over, which matters for debugging, logging, documentation and tools.

**Q3. How do you write a decorator that takes arguments?**
A: Add an outer function that receives the arguments and returns the actual decorator. Three levels: `def outer(args): def decorator(func): def wrapper(*a, **kw): ... return wrapper; return decorator`.

**Q4. In what order are stacked decorators applied?**
A: From the bottom (closest to `def`) to the top: `@a @b def f` equals `f = a(b(f))`. When called, `a`'s wrapper runs first (outermost).

**Q5. Give real-world uses of decorators.**
A: Logging, timing, caching (`lru_cache`), retry logic, authentication/permissions (`login_required`), input validation, registering routes in web frameworks (`@app.route`), test fixtures (`@pytest.fixture`).

**Q6. What is a context manager, and what problem does it solve?**
A: An object used with `with` that guarantees setup and cleanup (`__enter__` / `__exit__`), even if an exception happens. It prevents resource leaks: open files, locks, connections.

**Q7. What are the two ways to create a context manager?**
A: A class with `__enter__` and `__exit__`, or a generator function decorated with `@contextlib.contextmanager` that yields once (setup before `yield`, cleanup after, in `try/finally`).

**Q8. What does the return value of `__exit__` mean?**
A: If it returns a truthy value, an exception raised inside the `with` block is suppressed. If it returns `False`/`None`, the exception continues to propagate.

---

## ✅ Checklist before moving on

- [ ] I can explain "functions are objects" and closures with an example
- [ ] I can write a decorator from memory using the template, with `@functools.wraps`
- [ ] I wrote a `timer`, a `logger` and a `retry` decorator
- [ ] I can write a decorator with arguments (3 levels) and explain why it needs 3 levels
- [ ] I know the order of stacked decorators
- [ ] I can write a class-based decorator using `__call__`
- [ ] I can write a context manager as a class and with `@contextmanager`
- [ ] I know why cleanup goes in `finally`, and what `suppress` does

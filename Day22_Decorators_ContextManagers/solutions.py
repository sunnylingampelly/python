"""
Day 22 - Solutions: Decorators and Context Managers
Run:  python solutions.py
"""

import functools
import time
from contextlib import contextmanager


print("\n=== Exercise 1 ===")
def stars(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("*****")
        result = func(*args, **kwargs)
        print("*****")
        return result
    return wrapper


@stars
def hello():
    print("Hello")


hello()


print("\n=== Exercise 2 ===")
def double_result(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs) * 2
    return wrapper


@double_result
def add(a, b):
    return a + b


print(add(3, 4))
print(add.__name__)  # 'add' thanks to wraps


print("\n=== Exercise 3 ===")
def uppercase(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return wrapper


@uppercase
def greet(name):
    return f"hello {name}"


print(greet("ana"))


print("\n=== Exercise 4 ===")
def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1  # attribute on the function object
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


@count_calls
def tick():
    pass


tick(); tick(); tick()
print(tick.calls)


print("\n=== Exercise 5 ===")
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
        return result
    return wrapper


@timer
def waste_time(n):
    return sum(i * i for i in range(n))


print(waste_time(100_000))


print("\n=== Exercise 6 ===")
def max_calls(n):
    def decorator(func):
        calls = 0

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            nonlocal calls  # we change a variable from the outer function
            if calls >= n:
                raise RuntimeError(f"{func.__name__} can only be called {n} times")
            calls += 1
            return func(*args, **kwargs)
        return wrapper
    return decorator


@max_calls(2)
def send_email():
    return "sent"


print(send_email())
print(send_email())
try:
    send_email()
except RuntimeError as e:
    print(e)


print("\n=== Exercise 7 ===")
def retry(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(f"Attempt {attempt} failed")
                    if attempt == times:
                        raise
        return wrapper
    return decorator


attempts = {"n": 0}


@retry(times=3)
def flaky():
    attempts["n"] += 1
    if attempts["n"] < 3:
        raise ValueError("not yet")
    return "success"


print(flaky())


print("\n=== Exercise 8 ===")
def add_exclamation(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs) + "!"
    return wrapper


def make_title(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).title()
    return wrapper


def repeat_twice(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        s = func(*args, **kwargs)
        return s + s
    return wrapper


@add_exclamation
@make_title
def morning1():
    return "good morning"


@make_title
@add_exclamation
def morning2():
    return "good morning"


print(morning1())
print(morning2())


@repeat_twice        # applied last  -> (hi + "!") doubled
@add_exclamation     # applied first
def hi1():
    return "hi"


@add_exclamation     # applied last  -> ("hi" doubled) + "!"
@repeat_twice        # applied first
def hi2():
    return "hi"


print(hi1())
print(hi2())


print("\n=== Exercise 9 ===")
class Indenter:
    def __init__(self):
        self.level = 0

    def __enter__(self):
        self.level += 1
        return self

    def __exit__(self, exc_type, exc, tb):
        self.level -= 1
        return False

    def print(self, text):
        print("    " * self.level + text)


with Indenter() as ind:
    ind.print("level 1")
    with ind:
        ind.print("level 2")
    ind.print("level 1 again")


print("\n=== Exercise 10 ===")
@contextmanager
def section(title):
    print(f"--- {title} ---")
    try:
        yield
    finally:
        print(f"--- end of {title} ---")  # runs even on errors


with section("Report"):
    print("data")
try:
    with section("Broken"):
        raise ValueError("oops")
except ValueError:
    print("caught")


print("\n=== Exercise 11 ===")
def cache_for(seconds):
    def decorator(func):
        cache = {}  # args -> (value, time_saved)

        @functools.wraps(func)
        def wrapper(*args):
            now = time.monotonic()
            if args in cache:
                value, saved = cache[args]
                if now - saved < seconds:
                    return value          # still fresh
            value = func(*args)           # missing or expired
            cache[args] = (value, now)
            return value
        return wrapper
    return decorator


@cache_for(0.2)
def slow_square(x):
    print(f"computing {x}")
    return x * x


print(slow_square(4))
print(slow_square(4))
time.sleep(0.3)
print(slow_square(4))


print("\n=== Exercise 12 ===")
class transaction:  # lowercase name because it is used like a function
    def __init__(self, accounts):
        self.accounts = accounts

    def __enter__(self):
        self.backup = dict(self.accounts)  # copy
        return self.accounts

    def __exit__(self, exc_type, exc, tb):
        if exc_type is None:
            print("Committed")
            return False
        self.accounts.clear()
        self.accounts.update(self.backup)  # rollback, same dict object
        print(f"Rolled back: {exc}")
        return True                        # suppress the error


def transfer(accounts, src, dst, amount):
    accounts[src] -= amount
    if accounts[src] < 0:
        raise ValueError("Insufficient funds")
    accounts[dst] += amount


accounts = {"ana": 100, "bo": 50}
with transaction(accounts):
    transfer(accounts, "ana", "bo", 30)
print(accounts)
with transaction(accounts):
    transfer(accounts, "bo", "ana", 500)
print(accounts)


# The same thing with @contextmanager (alternative solution):
@contextmanager
def transaction2(accounts):
    backup = dict(accounts)
    try:
        yield accounts
    except Exception as e:      # an error inside the with-block arrives here
        accounts.clear()
        accounts.update(backup)
        print(f"Rolled back: {e}")  # not re-raised -> suppressed
    else:
        print("Committed")


with transaction2(accounts):
    transfer(accounts, "ana", "bo", 1000)
print(accounts)

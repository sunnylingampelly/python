"""
Day 22 - Decorators and Context Managers
Run:  python examples.py
"""

import functools
import os
import random
import tempfile
import time
from contextlib import contextmanager, suppress
from pathlib import Path


# ------------------------------------------------------------------
print("\n=== 1. Functions are objects (recap) ===")
# ------------------------------------------------------------------
def shout(text):
    return text.upper() + "!"


yell = shout                      # another name for the same function
print(yell("hi"))


def apply(func, value):           # function as an argument
    return func(value)


print(apply(shout, "hey"))


def make_greeter(greeting):       # function that returns a function (closure)
    def greet(name):
        return f"{greeting}, {name}"
    return greet


hello = make_greeter("Hello")
print(hello("Ana"), "| name:", shout.__name__)


# ------------------------------------------------------------------
print("\n=== 2. A decorator step by step ===")
# ------------------------------------------------------------------
def announce_simple(func):
    def wrapper():
        print("  Before the call")
        func()
        print("  After the call")
    return wrapper


def say_hello():
    print("  Hello!")


say_hello = announce_simple(say_hello)   # manual decoration
say_hello()


@announce_simple                          # same thing with @
def say_bye():
    print("  Bye!")


say_bye()


# ------------------------------------------------------------------
print("\n=== 3. *args, **kwargs, return value and functools.wraps ===")
# ------------------------------------------------------------------
def announce_no_wraps(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


def announce(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  Calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"  {func.__name__} returned {result}")
        return result
    return wrapper


@announce_no_wraps
def sub(a, b):
    """Subtract b from a."""
    return a - b


@announce
def add(a, b):
    """Add two numbers."""
    return a + b


print("Result:", add(2, 3))
print("Without wraps ->", sub.__name__, "|", sub.__doc__)
print("With wraps    ->", add.__name__, "|", add.__doc__)


# ------------------------------------------------------------------
print("\n=== 4. Timer decorator ===")
# ------------------------------------------------------------------
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  {func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper


@timer
def slow_sum(n):
    return sum(range(n))


print("sum =", slow_sum(1_000_000))


# ------------------------------------------------------------------
print("\n=== 5. Logger decorator ===")
# ------------------------------------------------------------------
def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        parts = [repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()]
        print(f"  -> {func.__name__}({', '.join(parts)})")
        result = func(*args, **kwargs)
        print(f"  <- {func.__name__} returned {result!r}")
        return result
    return wrapper


@log_calls
def greet(name, punctuation="!"):
    return f"Hi {name}{punctuation}"


greet("Ana", punctuation="?")


# ------------------------------------------------------------------
print("\n=== 6. Memoize (cache) decorator ===")
# ------------------------------------------------------------------
def memoize(func):
    cache = {}  # survives between calls thanks to the closure

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    wrapper.cache = cache  # expose it so we can look inside
    return wrapper


@memoize
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


start = time.perf_counter()
print("fib(80) =", fib(80), f"in {time.perf_counter() - start:.5f}s")
print("cached values:", len(fib.cache))


# ------------------------------------------------------------------
print("\n=== 7. login_required (simulation) ===")
# ------------------------------------------------------------------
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
    print("PermissionError:", e)
current_user["logged_in"] = True
print(view_profile())


# ------------------------------------------------------------------
print("\n=== 8. Decorators with arguments: repeat and retry ===")
# ------------------------------------------------------------------
def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(3)
def say(word):
    print(" ", word)


say("hi")


def retry(times=3, exceptions=(Exception,), delay=0.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"  Attempt {attempt} failed: {e}")
                    if attempt == times:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator


random.seed(3)  # fixed seed so the output is the same every run


@retry(times=5, exceptions=(ConnectionError,))
def unstable_download():
    if random.random() < 0.6:
        raise ConnectionError("network down")
    return "data downloaded"


print(unstable_download())


@retry(times=2, exceptions=(ValueError,))
def always_fails():
    raise ValueError("bad value")


try:
    always_fails()
except ValueError as e:
    print("Gave up:", e)


# ------------------------------------------------------------------
print("\n=== 9. Stacking decorators ===")
# ------------------------------------------------------------------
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


@italic
@bold
def text2():
    return "hello"


print("bold(italic(text)):", text())
print("italic(bold(text)):", text2())


# ------------------------------------------------------------------
print("\n=== 10. Class-based decorator ===")
# ------------------------------------------------------------------
class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        print(f"  Call {self.calls} of {self.func.__name__}")
        return self.func(*args, **kwargs)


@CountCalls
def ping():
    return "pong"


ping()
ping()
print("ping.calls =", ping.calls, "| name:", ping.__name__)


# ------------------------------------------------------------------
print("\n=== 11. Decorating a class + registry pattern ===")
# ------------------------------------------------------------------
PLUGINS = {}


def register(func):
    """Store the function in a dict and return it UNCHANGED."""
    PLUGINS[func.__name__] = func
    return func


@register
def to_upper(s):
    return s.upper()


@register
def reverse(s):
    return s[::-1]


for name, plugin in PLUGINS.items():
    print(f"  {name}: {plugin('python')}")


def add_greeting(cls):
    cls.greet = lambda self: f"Hello from {type(self).__name__}"
    return cls


@add_greeting
class Robot:
    pass


print(Robot().greet())


# ------------------------------------------------------------------
print("\n=== 12. Context manager with a class ===")
# ------------------------------------------------------------------
class Announce:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"  Entering {self.name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"  Leaving {self.name}")
        if exc_type:
            print(f"    An error happened: {exc_value}")
        return False  # do not hide errors


with Announce("block A") as a:
    print("  Inside", a.name)

try:
    with Announce("block B"):
        1 / 0
except ZeroDivisionError:
    print("  The error still reached us")


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *exc):
        self.elapsed = time.perf_counter() - self.start
        return False


with Timer() as t:
    sum(range(500_000))
print(f"  Timer measured {t.elapsed:.4f}s")


# ------------------------------------------------------------------
print("\n=== 13. @contextmanager ===")
# ------------------------------------------------------------------
@contextmanager
def timed(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"  {label}: {time.perf_counter() - start:.4f}s")


with timed("Sorting 1M numbers"):
    sorted(range(1_000_000, 0, -1))


@contextmanager
def change_dir(path):
    old = Path.cwd()
    os.chdir(path)
    try:
        yield Path(path)
    finally:
        os.chdir(old)


before = Path.cwd()
with tempfile.TemporaryDirectory() as tmp:
    with change_dir(tmp):
        Path("hello.txt").write_text("hi", encoding="utf-8")  # created inside tmp
        print("  Inside temp dir, files:", [p.name for p in Path.cwd().iterdir()])
    print("  Back in original dir:", Path.cwd() == before)
print("  Temp dir deleted:", not Path(tmp).exists())


@contextmanager
def tag(name):
    print(f"  <{name}>")
    try:
        yield
    finally:
        print(f"  </{name}>")


with tag("html"):
    with tag("body"):
        print("    content")


# ------------------------------------------------------------------
print("\n=== 14. contextlib.suppress and multiple managers ===")
# ------------------------------------------------------------------
with suppress(FileNotFoundError):
    os.remove("this_file_does_not_exist_123.txt")
    print("  (not printed)")
print("  FileNotFoundError was suppressed")

with tempfile.TemporaryDirectory() as tmp:
    src_path, dst_path = Path(tmp) / "in.txt", Path(tmp) / "out.txt"
    src_path.write_text("copy me", encoding="utf-8")
    with (
        open(src_path, encoding="utf-8") as src,
        open(dst_path, "w", encoding="utf-8") as dst,
    ):
        dst.write(src.read().upper())
    print("  Copied:", dst_path.read_text(encoding="utf-8"))

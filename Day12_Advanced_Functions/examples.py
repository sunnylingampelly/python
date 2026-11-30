"""
Day 12 - Advanced Functions: runnable examples
Run:  python examples.py
"""

import sys
from functools import cache, reduce

print("\n=== 1. lambda ===")


def double(x):
    return x * 2


double_l = lambda x: x * 2          # same thing (normally prefer def for named functions)
print("double(5) =", double(5), "| double_l(5) =", double_l(5))
add = lambda a, b: a + b
print("add(2, 3) =", add(2, 3))
parity = lambda n: "even" if n % 2 == 0 else "odd"
print("parity(7) =", parity(7))

print("\n=== 2. sorted / min / max with key= ===")
words = ["banana", "Kiwi", "apple", "fig"]
print("sorted:              ", sorted(words))
print("key=str.lower:       ", sorted(words, key=str.lower))
print("key=len:             ", sorted(words, key=len))
print("key=len, reverse:    ", sorted(words, key=len, reverse=True))
students = [("Ana", 91), ("Ben", 78), ("Cy", 85)]
print("students by score:   ", sorted(students, key=lambda s: s[1]))
products = [
    {"name": "Laptop", "price": 899},
    {"name": "Mouse", "price": 25},
    {"name": "Monitor", "price": 199},
]
print("cheapest:", min(products, key=lambda p: p["price"])["name"])
print("most expensive:", max(products, key=lambda p: p["price"])["name"])
by_price = sorted(products, key=lambda p: p["price"], reverse=True)
print("by price (high first):", list(map(lambda p: p["name"], by_price)))
people = [("Ana", 30), ("Ben", 25), ("Cy", 30), ("Al", 25)]
print("age asc, then name: ", sorted(people, key=lambda p: (p[1], p[0])))
print("age desc, then name:", sorted(people, key=lambda p: (-p[1], p[0])))

print("\n=== 3. map ===")
prices = [10, 25, 40]
print("with tax:", list(map(lambda p: p * 1.2, prices)))
print("str -> int:", list(map(int, ["3", "7", "12"])))
names = ["  ana ", "BEN", "cy  "]
print("clean names:", list(map(str.title, map(str.strip, names))))
print("from user text '4 8 15':", list(map(int, "4 8 15".split())))
print("two lists:", list(map(lambda a, b: a * b, [1, 2, 3], [10, 20, 30])))
m = map(int, ["1", "2"])
print("map object:", type(m).__name__, "| first use:", list(m), "| second use:", list(m))

print("\n=== 4. filter ===")
numbers = [5, 12, 7, 20, 3, 18]
print("> 10:", list(filter(lambda n: n > 10, numbers)))
print("even:", list(filter(lambda n: n % 2 == 0, numbers)))
print("remove empty strings:", list(filter(None, ["hello", "", "world", "", "!"])))
orders = [120, 45, 300, 80]
print("big orders with tax:", list(map(lambda x: x * 1.2, filter(lambda x: x >= 100, orders))))

print("\n=== 5. reduce ===")
nums = [1, 2, 3, 4]
print("sum with reduce:", reduce(lambda acc, x: acc + x, nums))
print("product with start 1:", reduce(lambda acc, x: acc * x, nums, 1))
print("empty list with start 0:", reduce(lambda acc, x: acc + x, [], 0))
print("longest word:", reduce(lambda a, b: a if len(a) >= len(b) else b, ["hi", "hello", "hey"]))
# Show the steps
steps = []
reduce(lambda acc, x: steps.append(f"{acc}+{x}={acc + x}") or acc + x, nums)
print("steps:", steps)

print("\n=== 6. any / all ===")
print("any([False, False, True]) =", any([False, False, True]))
print("all([True, True, False])  =", all([True, True, False]))
print("any([]) =", any([]), "| all([]) =", all([]))
scores = [72, 88, 95, 60]
print("everyone passed (>= 50):", all(map(lambda s: s >= 50, scores)))
print("someone got >= 90:", any(map(lambda s: s >= 90, scores)))
password = "Secret2026"
print("password has a digit and an uppercase:",
      any(map(str.isdigit, password)) and any(map(str.isupper, password)))

print("\n=== 7a. Recursion: countdown ===")


def countdown(n):
    if n == 0:                     # base case
        print("Liftoff!")
        return
    print(n)
    countdown(n - 1)               # recursive case


countdown(3)

print("\n=== 7b. Recursion: factorial (with a call trace) ===")


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def factorial_traced(n, depth=0):
    indent = "  " * depth
    print(f"{indent}factorial({n}) called")
    if n <= 1:
        print(f"{indent}base case -> 1")
        return 1
    result = n * factorial_traced(n - 1, depth + 1)
    print(f"{indent}returns {result}")
    return result


print("factorial(5) =", factorial(5))
factorial_traced(4)

print("\n=== 7c. Recursion: sum of digits ===")


def sum_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


print("sum_digits(4096) =", sum_digits(4096))

print("\n=== 7d. Recursion: Fibonacci (slow, cached, loop) ===")
call_count = 0


def fib(n):
    global call_count              # only to count calls for this demo
    call_count += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print("first 10:", list(map(fib, range(10))))
call_count = 0
print("fib(20) =", fib(20), "needed", f"{call_count:,}", "calls!")


@cache
def fast_fib(n):
    if n < 2:
        return n
    return fast_fib(n - 1) + fast_fib(n - 2)


print("fast_fib(100) =", fast_fib(100))


def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


print("fib_loop(100) =", fib_loop(100))

print("\n=== 7e. Recursion on nested data ===")


def deep_sum(items):
    total = 0
    for item in items:
        if isinstance(item, list):
            total += deep_sum(item)
        else:
            total += item
    return total


print("deep_sum([1, [2, 3], [4, [5, [6]]]]) =", deep_sum([1, [2, 3], [4, [5, [6]]]]))

folders = {
    "name": "root",
    "files": 2,
    "children": [
        {"name": "docs", "files": 5, "children": []},
        {"name": "src", "files": 3, "children": [
            {"name": "utils", "files": 4, "children": []},
        ]},
    ],
}


def count_files(folder):
    total = folder["files"]
    for child in folder["children"]:
        total += count_files(child)
    return total


print("files in all folders:", count_files(folders))

print("\n=== 7f. Recursion limit ===")
print("recursion limit:", sys.getrecursionlimit())


def no_base_case(n):
    return no_base_case(n + 1)


try:                                # try/except is Day 17 - used here only to keep running
    no_base_case(1)
except RecursionError as error:
    print("RecursionError:", error)

print("\n=== 8. Higher-order functions ===")


def apply_to_all(func, items):
    result = []
    for item in items:
        result.append(func(item))
    return result


print(apply_to_all(str.upper, ["a", "b"]))
print(apply_to_all(lambda x: x ** 2, [1, 2, 3]))


def repeat(func, times):
    for _ in range(times):
        func()


repeat(lambda: print("Hi!"), 3)

print("\n=== 9. Functions that return functions ===")


def make_multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply                 # no () - return the function itself


double = make_multiplier(2)
triple = make_multiplier(3)
print("double(10) =", double(10), "| triple(10) =", triple(10))

print("\n=== 10. Closures ===")
print("triple remembers factor =", triple.__closure__[0].cell_contents)


def make_counter(start=0):
    count = start

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


clicks = make_counter()
views = make_counter(100)
print("clicks:", clicks(), clicks(), clicks())
print("views:", views())


def make_formatter(currency, decimals=2):
    def fmt(amount):
        return f"{amount:,.{decimals}f} {currency}"
    return fmt


eur = make_formatter("EUR")
yen = make_formatter("JPY", 0)
print(eur(1234.5), "|", yen(98000))

funcs = []
for i in range(3):
    funcs.append(lambda: i)
print("late binding bug:", list(map(lambda f: f(), funcs)))
funcs = []
for i in range(3):
    funcs.append(lambda i=i: i)
print("fixed with i=i:  ", list(map(lambda f: f(), funcs)))

print("\n=== 11. Decorator preview: wrapping a function ===")


def shout(func):
    def wrapper(text):
        return func(text).upper() + "!!!"
    return wrapper


def greet(name):
    return f"hello {name}"


loud_greet = shout(greet)
print(greet("ana"))
print(loud_greet("ana"))


def count_calls(func):
    calls = 0

    def wrapper(*args, **kwargs):
        nonlocal calls
        calls += 1
        print(f"call #{calls} of {func.__name__}")
        return func(*args, **kwargs)

    return wrapper


def add_numbers(a, b):
    return a + b


add_numbers = count_calls(add_numbers)
print(add_numbers(2, 3))
print(add_numbers(10, b=5))

print("\nDone! All Day 12 examples ran.")

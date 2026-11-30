"""
Day 12 - Advanced Functions: solutions
Compare with your own answers. Different code can also be correct!
"""

from functools import reduce

# ---------------------------------------------------------------
print("\n--- Exercise 1 ---")
area = lambda width, height: width * height
print(area(3, 4))

# ---------------------------------------------------------------
print("\n--- Exercise 2 ---")
cities = [("Lisbon", 0.5), ("Tokyo", 37.4), ("Lagos", 15.4), ("Delhi", 32.9)]
by_population = sorted(cities, key=lambda c: c[1], reverse=True)
print(list(map(lambda c: c[0], by_population)))

# ---------------------------------------------------------------
print("\n--- Exercise 3 ---")
celsius = [0, 20, 37, 100]
fahrenheit = list(map(lambda c: round(c * 9 / 5 + 32, 1), celsius))
print(fahrenheit)

# ---------------------------------------------------------------
print("\n--- Exercise 4 ---")
emails = ["ana@mail.com", "ben.mail.com", "cy@work.com", "dee@site.org"]
valid = list(filter(lambda e: "@" in e and e.endswith(".com"), emails))
print(valid)

# ---------------------------------------------------------------
print("\n--- Exercise 5 ---")
products = [
    {"name": "Phone", "price": 699, "stock": 4},
    {"name": "Cable", "price": 9, "stock": 0},
    {"name": "Case", "price": 19, "stock": 12},
]
print("All in stock:", all(map(lambda p: p["stock"] > 0, products)))
print("Any expensive:", any(map(lambda p: p["price"] > 100, products)))
out = filter(lambda p: p["stock"] == 0, products)
print("Out of stock:", list(map(lambda p: p["name"], out)))

# ---------------------------------------------------------------
print("\n--- Exercise 6 ---")
numbers = [1, 2, 3, 4, 5]
digits = [4, 0, 9, 6]
print("Product:", reduce(lambda acc, x: acc * x, numbers, 1))
print("Number:", reduce(lambda acc, d: acc * 10 + d, digits, 0))
# 0*10+4=4 -> 4*10+0=40 -> 40*10+9=409 -> 409*10+6=4096

# ---------------------------------------------------------------
print("\n--- Exercise 7 ---")
players = [("Dee", 870), ("Ben", 640), ("Cy", 950), ("Ana", 870)]
ranked = sorted(players, key=lambda p: (-p[1], p[0]))   # score desc, name asc
for rank, (name, score) in enumerate(ranked, start=1):
    print(f"{rank}. {name} {score}")

# ---------------------------------------------------------------
print("\n--- Exercise 8 ---")


def power(base, exp):
    """Return base ** exp for exp >= 0, recursively."""
    if exp == 0:                         # base case: anything ** 0 == 1
        return 1
    return base * power(base, exp - 1)


def list_sum(items):
    """Return the sum of a list, recursively."""
    if not items:                        # base case: empty list
        return 0
    return items[0] + list_sum(items[1:])


print(power(2, 10))
print(power(7, 0))
print(list_sum([1, 2, 3, 4, 5]))
print(list_sum([]))

# ---------------------------------------------------------------
print("\n--- Exercise 9 ---")


def is_palindrome(text):
    """Return True if text reads the same backwards (case-insensitive)."""
    text = text.lower()
    if len(text) <= 1:                   # base case
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])     # check the inside


def reverse_text(text):
    """Return text reversed, recursively."""
    if text == "":
        return ""
    return reverse_text(text[1:]) + text[0]


print(is_palindrome("Racecar"))
print(is_palindrome("Python"))
print(reverse_text("Python"))

# ---------------------------------------------------------------
print("\n--- Exercise 10 ---")


def flatten(items):
    """Return a flat list with all values from a nested list."""
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))   # solve the inner list the same way
        else:
            result.append(item)
    return result


print(flatten([1, [2, [3, 4]], [[5], 6], 7]))

# ---------------------------------------------------------------
print("\n--- Exercise 11 ---")


def make_discount(percent):
    """Return a function that applies `percent` discount to a price."""
    def apply(price):
        return round(price * (1 - percent / 100), 2)
    return apply


def make_limiter(max_calls):
    """Return a function that answers 'OK' max_calls times, then 'Limit reached'."""
    calls = 0

    def limiter():
        nonlocal calls
        if calls >= max_calls:
            return "Limit reached"
        calls += 1
        return "OK"

    return limiter


black_friday = make_discount(20)
staff = make_discount(32.5)
print(black_friday(100))
print(staff(100))
api = make_limiter(3)
print(api(), api(), api(), api(), api())

# ---------------------------------------------------------------
print("\n--- Exercise 12 ---")


def pipeline(*funcs):
    """Return a function that passes a value through all funcs, in order."""
    def run(value):
        for func in funcs:
            value = func(value)
        return value
    return run


def pipeline_reduce(*funcs):
    """Same as pipeline, written with reduce."""
    return lambda value: reduce(lambda acc, func: func(acc), funcs, value)


def log_calls(func):
    """Return a wrapper that prints the call before running func."""
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__} with {args}")
        return func(*args, **kwargs)
    return wrapper


slugify = pipeline(str.strip, str.lower, lambda s: s.replace(" ", "-"))
print(slugify("  Hello World  "))
slugify2 = pipeline_reduce(str.strip, str.lower, lambda s: s.replace(" ", "-"))
print(slugify2("My Blog Post Title"))


def add(a, b):
    return a + b


logged_add = log_calls(add)
print(logged_add(2, 3))

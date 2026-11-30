"""
Day 11 - Functions: solutions
Compare with your own answers. Different code can also be correct!
"""

# ---------------------------------------------------------------
print("\n--- Exercise 1 ---")


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


for c in (0, 100, -40):
    print(f"{c} C = {celsius_to_fahrenheit(c)} F")

# ---------------------------------------------------------------
print("\n--- Exercise 2 ---")


def is_even(n):
    """Return True if n is even."""
    return n % 2 == 0          # the comparison is already True/False


print(is_even(4), is_even(7), is_even(0))

# ---------------------------------------------------------------
print("\n--- Exercise 3 ---")


def greet(name, greeting="Hello", punctuation="!"):
    """Return a greeting like 'Hello, Ana!'."""
    return f"{greeting}, {name}{punctuation}"


print(greet("Ana"))
print(greet("Ben", "Hi"))
print(greet("Cy", punctuation="?", greeting="Welcome"))

# ---------------------------------------------------------------
print("\n--- Exercise 4 ---")


def stats(numbers):
    """Return (minimum, maximum, average rounded to 2 decimals)."""
    avg = round(sum(numbers) / len(numbers), 2)
    return min(numbers), max(numbers), avg


low, high, avg = stats([8, 3, 15])
print(f"min={low} max={high} avg={avg}")

# ---------------------------------------------------------------
print("\n--- Exercise 5 ---")


def average(*numbers):
    """Return the average of any amount of numbers (0 if none)."""
    if not numbers:             # empty tuple is falsy
        return 0
    return sum(numbers) / len(numbers)


print(average(2, 4, 6))
print(average(10))
print(average())

# ---------------------------------------------------------------
print("\n--- Exercise 6 ---")


def build_url(base, **params):
    """Return base plus '?key=value&...' built from the keyword arguments."""
    if not params:
        return base
    parts = []
    for key, value in params.items():
        parts.append(f"{key}={value}")
    return base + "?" + "&".join(parts)


print(build_url("https://shop.com/search", q="shoes", size=42, color="red"))
print(build_url("https://shop.com/home"))

# ---------------------------------------------------------------
print("\n--- Exercise 7 ---")


def add_tag(tag, tags=None):
    """Add tag to tags (a NEW list is created when tags is not given)."""
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


print(add_tag("urgent"))
print(add_tag("later"))

# ---------------------------------------------------------------
print("\n--- Exercise 8 ---")


def format_price(amount, *, currency="EUR", decimals=2):
    """Return the amount as text with a fixed number of decimals and a currency."""
    return f"{amount:.{decimals}f} {currency}"     # nested {} inside the format spec


print(format_price(12.5))
print(format_price(1999, currency="JPY", decimals=0))
print(format_price(7.125, decimals=3, currency="USD"))

# ---------------------------------------------------------------
print("\n--- Exercise 9 ---")


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    return a / b


OPS = {"+": add, "-": sub, "*": mul, "/": div}


def calculate(a, op, b):
    """Calculate 'a op b' using the OPS table."""
    if op not in OPS:
        return "Unknown operator"
    if op == "/" and b == 0:
        return "Cannot divide by zero"
    func = OPS[op]            # get the function from the dict...
    return func(a, b)         # ...and call it


print(calculate(10, "+", 3))
print(calculate(10, "-", 3))
print(calculate(10, "*", 3))
print(calculate(10, "/", 0))
print(calculate(10, "^", 3))

# ---------------------------------------------------------------
print("\n--- Exercise 10 ---")


def check_password(password):
    """Return a list of problems with the password ([] means it is strong).

    Rules: at least 8 characters, at least one digit, one uppercase
    and one lowercase letter.
    """
    problems = []
    if len(password) < 8:
        problems.append("too short")
    has_digit = has_upper = has_lower = False
    for ch in password:
        if ch.isdigit():
            has_digit = True
        elif ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
    if not has_digit:
        problems.append("no digit")
    if not has_upper:
        problems.append("no uppercase")
    if not has_lower:
        problems.append("no lowercase")
    return problems


for pw in ("abc", "password123", "Secret2026"):
    print(pw, "->", check_password(pw))

# ---------------------------------------------------------------
print("\n--- Exercise 11 ---")


def make_account(balance):
    """Return (deposit, withdraw) functions that share one balance."""

    def deposit(amount):
        nonlocal balance
        balance += amount
        return balance

    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return "Insufficient funds"
        balance -= amount
        return balance

    return deposit, withdraw


deposit, withdraw = make_account(100)
print(deposit(50))
print(withdraw(30))
print(withdraw(500))
print(deposit(0))

# ---------------------------------------------------------------
print("\n--- Exercise 12 ---")


def make_report(orders, *, min_total=0):
    """Return {customer: total} for totals >= min_total, highest total first.

    Pure function: it does not print and does not change `orders`.
    """
    totals = {}
    for order in orders:
        name = order["customer"]
        totals[name] = totals.get(name, 0) + order["amount"]

    report = {}
    for name in sorted(totals, key=totals.get, reverse=True):
        if totals[name] >= min_total:
            report[name] = totals[name]
    return report


orders = [
    {"customer": "Ana", "amount": 120},
    {"customer": "Ben", "amount": 60},
    {"customer": "Ana", "amount": 50},
    {"customer": "Cy", "amount": 90},
]
orders_before = [dict(o) for o in orders]
print(make_report(orders))
print(make_report(orders, min_total=80))
print("orders unchanged:", orders == orders_before)

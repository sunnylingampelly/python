"""
Day 11 - Functions: runnable examples
Run:  python examples.py
"""

print("\n=== 1. Why functions? ===")


def print_total(price):
    tax = price * 0.2
    print(f"Total: {price + tax:.2f}")


print_total(100)
print_total(250)

print("\n=== 2. Defining and calling ===")


def greet():
    print("Hello!")


greet()
print("greet without () is just the object:", type(greet).__name__)

print("\n=== 3. Parameters vs arguments ===")


def describe_pet(animal, name):        # animal, name = parameters
    print(f"I have a {animal} called {name}.")


describe_pet("dog", "Rex")             # "dog", "Rex" = arguments
describe_pet("Rex", "dog")             # order matters!

print("\n=== 4. return ===")


def add(a, b):
    return a + b


result = add(3, 4)
print("add(3, 4) =", result)
print("add(10, add(1, 2)) =", add(10, add(1, 2)))


def add_print(a, b):
    print("inside add_print:", a + b)


x = add_print(3, 4)
print("add_print returned:", x)


def check_age(age):
    if age < 0:
        return "Invalid age"           # guard clause - stops here
    if age < 18:
        return "Minor"
    return "Adult"


for age in (-5, 12, 30):
    print(f"check_age({age}) -> {check_age(age)}")


def min_max(numbers):
    return min(numbers), max(numbers)  # returns ONE tuple


low, high = min_max([4, 9, 1, 7])
print("low:", low, "high:", high, "| raw return:", min_max([4, 9, 1, 7]))

print("\n=== 5. Default parameters + the mutable default trap ===")


def greet_person(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print(greet_person("Ana"))
print(greet_person("Ana", "Good morning"))


def add_item_bad(item, cart=[]):       # BAD: one shared list
    cart.append(item)
    return cart


print("bad: ", add_item_bad("apple"))
print("bad: ", add_item_bad("bread"), "<- 'apple' is still there!")


def add_item(item, cart=None):         # GOOD
    if cart is None:
        cart = []
    cart.append(item)
    return cart


print("good:", add_item("apple"))
print("good:", add_item("bread"))

print("\n=== 6. Keyword arguments ===")


def book_flight(origin, destination, passengers=1, seat_class="economy"):
    return f"{passengers} x {origin} -> {destination} ({seat_class})"


print(book_flight("Lisbon", "Paris"))
print(book_flight(destination="Rome", origin="Madrid", seat_class="business"))
print(book_flight("Oslo", "Berlin", seat_class="first"))

print("\n=== 7. *args ===")


def total(*numbers):
    print("  numbers is a", type(numbers).__name__, numbers)
    return sum(numbers)


print("total(1, 2, 3) =", total(1, 2, 3))
print("total() =", total())


def make_order(customer, *items):
    return f"{customer} ordered: {', '.join(items)}"


print(make_order("Ana", "pizza", "salad", "juice"))
nums = [4, 5, 6]
print("total(*nums) =", total(*nums))

print("\n=== 8. **kwargs ===")


def create_profile(name, **details):
    print("  details is a", type(details).__name__)
    profile = {"name": name}
    profile.update(details)
    return profile


print(create_profile("Lena", age=29, city="Berlin", job="Dev"))
options = {"greeting": "Hi"}
print(greet_person("Ben", **options))


def show_all(a, b=2, *args, c, d=4, **kwargs):
    print(" ", a, b, args, c, d, kwargs)


show_all(1, 20, 30, 40, c=3, e=5)

print("\n=== 9. Keyword-only (*) and positional-only (/) ===")


def transfer(amount, *, to_account, confirm=False):
    return f"Sent {amount} to {to_account} (confirm={confirm})"


print(transfer(100, to_account="DE123"))
print(transfer(50, to_account="PT999", confirm=True))
# transfer(100, "DE123") -> TypeError


def area(width, height, /):
    return width * height


print("area(3, 4) =", area(3, 4))
# area(width=3, height=4) -> TypeError

print("\n=== 10. Scope: local, global, LEGB ===")
tax_rate = 0.2                         # global


def price_with_tax(price):
    tax = price * tax_rate             # tax is local, tax_rate is global
    return price + tax


print("price_with_tax(100) =", price_with_tax(100))
print("'tax' exists outside the function?", "tax" in globals())

x = "global"


def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print("  inner sees:", x)

    inner()
    print("  outer sees:", x)


outer()
print("  module sees:", x)

count = 0


def increment_global():
    global count                       # works, but use rarely
    count += 1


increment_global()
increment_global()
print("count after 2 calls (global):", count)


def increment(value):                  # better: pass in, return out
    return value + 1


count = increment(count)
print("count after increment(count):", count)


def make_counter():
    steps = 0

    def step():
        nonlocal steps                 # change the enclosing variable
        steps += 1
        return steps

    return step


counter = make_counter()
print("counter:", counter(), counter(), counter())

print("\n=== 11. Docstrings ===")


def bmi(weight_kg, height_m):
    """Return the Body Mass Index.

    Args:
        weight_kg: weight in kilograms.
        height_m: height in metres.

    Returns:
        The BMI rounded to 1 decimal place.
    """
    return round(weight_kg / height_m ** 2, 1)


print("bmi(70, 1.75) =", bmi(70, 1.75))
print("first docstring line:", bmi.__doc__.splitlines()[0])

print("\n=== 12. Functions are first-class objects ===")


def shout(text):
    return text.upper() + "!"


yell = shout                           # assign (no call)
print("yell('hi') =", yell("hi"))


def subtract(a, b):
    return a - b


operations = {"+": add, "-": subtract}  # store in a dict
for symbol, func in operations.items():
    print(f"  10 {symbol} 3 = {func(10, 3)}")


def apply_twice(func, value):          # pass a function as an argument
    return func(func(value))


def double(n):
    return n * 2


print("apply_twice(double, 3) =", apply_twice(double, 3))
print("sorted by len:", sorted(["kiwi", "banana", "fig"], key=len))
print("function name:", double.__name__)

print("\n=== 13. Pure vs impure functions ===")


def add_tax(price, rate):              # pure
    return price * (1 + rate)


def add_bonus_impure(scores):          # impure: changes its argument
    scores.append(10)
    return scores


def with_bonus(scores):                # pure: returns a NEW list
    return scores + [10]


my_scores = [7, 8]
print("pure add_tax(100, 0.2) =", add_tax(100, 0.2))
new_scores = with_bonus(my_scores)
print("pure with_bonus ->", new_scores, "| original:", my_scores)
add_bonus_impure(my_scores)
print("after impure function, original:", my_scores)

print("\n=== 14. Real-world example: invoice ===")


def calculate_invoice(items, *, discount=0.0, tax_rate=0.2):
    """Return (subtotal, discount_amount, tax, total) for a list of (name, price, qty)."""
    subtotal = 0
    for _name, price, qty in items:
        subtotal += price * qty
    discount_amount = subtotal * discount
    taxed = subtotal - discount_amount
    tax = taxed * tax_rate
    return subtotal, discount_amount, tax, taxed + tax


order = [("Keyboard", 45.0, 1), ("Mouse", 20.0, 2)]
sub, disc, tax, grand_total = calculate_invoice(order, discount=0.1)
print(f"Subtotal {sub:.2f} | Discount {disc:.2f} | Tax {tax:.2f} | Total {grand_total:.2f}")

print("\nDone! All Day 11 examples ran.")

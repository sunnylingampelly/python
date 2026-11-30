# Day 11 — Functions

**Date:** Friday 11 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Understand **why** we write functions.
- Define functions with `def` and call them.
- Know the difference between **parameters** and **arguments**.
- Use `return` — including returning **multiple values**.
- Use **default parameters** and avoid the **mutable default trap**.
- Call functions with **keyword arguments**.
- Accept any number of arguments with **`*args`** and **`**kwargs`**.
- Use **keyword-only** (`*`) and **positional-only** (`/`) parameters.
- Understand **scope**: the LEGB rule, `global` and `nonlocal`.
- Write **docstrings**.
- Understand that functions are **first-class objects**.
- Know what a **pure function** is and why it is good.

---

## 1. Why functions?

Imagine you make tea every morning. You don't think about every small step each time — you just "make tea". A **function** is the same: you give a **name** to a group of steps, and then you use the name.

Without functions:

```python
price = 100
tax = price * 0.2
print(f"Total: {price + tax:.2f}")

price = 250
tax = price * 0.2
print(f"Total: {price + tax:.2f}")
```

With a function:

```python
def print_total(price):
    tax = price * 0.2
    print(f"Total: {price + tax:.2f}")

print_total(100)    # Output: Total: 120.00
print_total(250)    # Output: Total: 300.00
```

Benefits:
1. **DRY — Don't Repeat Yourself.** Write once, use many times.
2. **Easy to change.** The tax becomes 23%? Change **one** line.
3. **Readable.** `print_total(100)` explains itself.
4. **Testable.** You can check one small piece at a time.
5. **Organised.** Big programs become many small, simple pieces.

You have already used many functions: `print()`, `len()`, `input()`, `sorted()`. Today you build your own.

---

## 2. Defining and calling a function

```python
def greet():                 # 1. def + name + () + :
    print("Hello!")          # 2. the body is indented

greet()                      # 3. call it with ()
# Output: Hello!
```

- `def` = "define".
- Names follow the same rules as variables: `snake_case`, a **verb** is good (`calculate_tax`, `send_email`).
- The code inside does **not** run when Python reads `def`. It runs only when you **call** the function.
- You must define a function **before** you call it.

```python
greet          # no () -> nothing happens, this is just the function object
greet()        # with () -> the function runs
```

---

## 3. Parameters vs arguments

```python
def greet(name):              # name is a PARAMETER (a placeholder)
    print(f"Hello, {name}!")

greet("Ana")                  # "Ana" is an ARGUMENT (the real value)
# Output: Hello, Ana!
```

Analogy: a **parameter** is an empty box with a label on a form ("Name: ____"). An **argument** is what you write in the box.

Several parameters:

```python
def describe_pet(animal, name):
    print(f"I have a {animal} called {name}.")

describe_pet("dog", "Rex")    # Output: I have a dog called Rex.
describe_pet("Rex", "dog")    # Output: I have a Rex called dog.  <- order matters!
```

Wrong number of arguments → error:

```python
describe_pet("dog")
# TypeError: describe_pet() missing 1 required positional argument: 'name'
```

---

## 4. `return` — giving a value back

`print` **shows** a value on the screen. `return` **gives** the value back to the code that called the function, so you can use it.

```python
def add(a, b):
    return a + b

result = add(3, 4)
print(result)            # Output: 7
print(add(10, add(1, 2)))  # Output: 13   (use the result directly)
```

Analogy: `print` is a waiter **telling** you the price. `return` is the waiter **handing you** the bill — you can now do something with it.

```python
def add_print(a, b):
    print(a + b)          # shows, but returns nothing

x = add_print(3, 4)       # Output: 7
print(x)                  # Output: None
```

A function **without** `return` (or with an empty `return`) returns `None`.

`return` **ends** the function immediately:

```python
def check_age(age):
    if age < 0:
        return "Invalid age"     # stops here
    if age < 18:
        return "Minor"
    return "Adult"

print(check_age(-5))   # Output: Invalid age
print(check_age(30))   # Output: Adult
```

This "return early" style (also called a **guard clause**) avoids deep `if/else` nesting.

### Returning multiple values

```python
def min_max(numbers):
    return min(numbers), max(numbers)    # actually returns ONE tuple

low, high = min_max([4, 9, 1, 7])        # unpack the tuple (Day 9!)
print(low, high)                         # Output: 1 9
print(min_max([4, 9, 1, 7]))             # Output: (1, 9)
```

---

## 5. Default parameters

Give a parameter a default value. If the caller doesn't pass it, the default is used.

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Ana"))              # Output: Hello, Ana!
print(greet("Ana", "Good morning"))  # Output: Good morning, Ana!
```

Rule: parameters **with** defaults must come **after** parameters without defaults.

```python
def f(a=1, b):    # SyntaxError: parameter without a default follows parameter with a default
    ...
```

### ⚠️ The mutable default trap (famous interview question!)

Default values are created **once**, when the function is **defined** — not every time it is called.

```python
def add_item(item, cart=[]):     # ❌ the SAME list is reused on every call
    cart.append(item)
    return cart

print(add_item("apple"))   # Output: ['apple']
print(add_item("bread"))   # Output: ['apple', 'bread']   <- surprise!
```

Analogy: a restaurant gives every new customer the **same** shared notebook for their order. The second customer sees the first customer's order.

The fix: use `None` as the default and create a new list inside.

```python
def add_item(item, cart=None):   # ✅
    if cart is None:
        cart = []
    cart.append(item)
    return cart

print(add_item("apple"))   # Output: ['apple']
print(add_item("bread"))   # Output: ['bread']
```

Never use `[]`, `{}` or `set()` as a default value. Use `None`.

---

## 6. Keyword arguments

You can pass arguments **by name**. Then the order does not matter, and the call is easier to read.

```python
def book_flight(origin, destination, passengers=1, seat_class="economy"):
    return f"{passengers} x {origin} -> {destination} ({seat_class})"

print(book_flight("Lisbon", "Paris"))
# Output: 1 x Lisbon -> Paris (economy)
print(book_flight(destination="Rome", origin="Madrid", seat_class="business"))
# Output: 1 x Madrid -> Rome (business)
print(book_flight("Oslo", "Berlin", seat_class="first"))   # mix: positional first
# Output: 1 x Oslo -> Berlin (first)
```

Rule: positional arguments **first**, then keyword arguments.

```python
book_flight(origin="Oslo", "Berlin")   # SyntaxError: positional argument follows keyword argument
```

---

## 7. `*args` — any number of positional arguments

The `*` collects all **extra positional** arguments into a **tuple**.

```python
def total(*numbers):
    print(numbers)             # a tuple
    return sum(numbers)

print(total(1, 2, 3))          # Output: (1, 2, 3)  then  6
print(total())                 # Output: ()  then  0
```

`args` is just the usual name; the `*` is what matters.

Mix with normal parameters:

```python
def make_order(customer, *items):
    return f"{customer} ordered: {', '.join(items)}"

print(make_order("Ana", "pizza", "salad", "juice"))
# Output: Ana ordered: pizza, salad, juice
```

**Unpacking a list into arguments** (the other direction):

```python
nums = [4, 5, 6]
print(total(*nums))     # same as total(4, 5, 6) -> 15
```

---

## 8. `**kwargs` — any number of keyword arguments

The `**` collects all **extra keyword** arguments into a **dict**.

```python
def create_profile(name, **details):
    profile = {"name": name}
    profile.update(details)
    return profile

print(create_profile("Lena", age=29, city="Berlin", job="Dev"))
# Output: {'name': 'Lena', 'age': 29, 'city': 'Berlin', 'job': 'Dev'}
```

Unpacking a dict into keyword arguments:

```python
options = {"greeting": "Hi"}
print(greet("Ben", **options))    # same as greet("Ben", greeting="Hi") -> Hi, Ben!
```

### Full order of parameters

```python
def f(a, b=2, *args, c, d=4, **kwargs):
    print(a, b, args, c, d, kwargs)

f(1, 20, 30, 40, c=3, e=5)
# Output: 1 20 (30, 40) 3 4 {'e': 5}
```

Order: **normal → defaults → `*args` → keyword-only → `**kwargs`**.

Real world: `print(*objects, sep=" ", end="\n")` is exactly this kind of function!

---

## 9. Keyword-only and positional-only parameters

### Keyword-only: everything after `*` must be passed by name

```python
def transfer(amount, *, to_account, confirm=False):
    return f"Sent {amount} to {to_account} (confirm={confirm})"

print(transfer(100, to_account="DE123"))     # ✅
# transfer(100, "DE123")                     # ❌ TypeError: takes 1 positional argument but 2 were given
```

Why? It forces clear calls. `transfer(100, "DE123", True)` — what is `True`? Nobody knows. `confirm=True` is obvious.

### Positional-only: everything before `/` must be passed by position

```python
def area(width, height, /):
    return width * height

print(area(3, 4))            # ✅ 12
# area(width=3, height=4)    # ❌ TypeError
```

Why? The parameter names become "private" — you can rename them later without breaking anyone's code. Many built-ins work like this: `len(obj, /)`, you can't write `len(obj=[1])`.

Both together:

```python
def f(pos_only, /, normal, *, kw_only):
    ...
f(1, 2, kw_only=3)           # ✅
f(1, normal=2, kw_only=3)    # ✅
```

---

## 10. Scope — where a variable lives

**Scope** = the part of the program where a name is visible.

Analogy: variables inside a function are like things in a **hotel room**. Guests in that room can use them; people outside can't see them. Things in the **lobby** (global) can be seen from every room.

```python
tax_rate = 0.2                # GLOBAL - visible everywhere

def price_with_tax(price):
    tax = price * tax_rate    # tax is LOCAL - only inside this function
    return price + tax

print(price_with_tax(100))    # Output: 120.0
print(tax)                    # NameError: name 'tax' is not defined
```

### The LEGB rule

When Python looks for a name, it searches in this order:

1. **L**ocal — inside the current function
2. **E**nclosing — inside any outer function (for nested functions)
3. **G**lobal — at the top level of the file
4. **B**uilt-in — Python's own names (`print`, `len`, `sum`...)

```python
x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)
    inner()

outer()        # Output: local
```

Remove `x = "local"` → prints `enclosing`. Remove that too → prints `global`.

⚠️ Don't use built-in names for your variables:

```python
list = [1, 2, 3]       # now "list" points to YOUR list...
list("abc")            # TypeError: 'list' object is not callable
```

### Assigning inside a function creates a LOCAL variable

```python
count = 0

def increment():
    count = count + 1     # UnboundLocalError!
```

Because you **assign** to `count`, Python decides `count` is local for the whole function — and the local one has no value yet.

### `global` — change a global variable (use rarely!)

```python
count = 0

def increment():
    global count
    count += 1

increment()
increment()
print(count)       # Output: 2
```

Better: pass values in and `return` the new value. Global state makes bugs hard to find.

```python
def increment(count):
    return count + 1

count = increment(count)   # clear and safe
```

### `nonlocal` — change a variable of the enclosing function

```python
def make_counter():
    count = 0
    def step():
        nonlocal count
        count += 1
        return count
    return step

counter = make_counter()
print(counter(), counter(), counter())   # Output: 1 2 3
```

(This is a **closure** — tomorrow's topic!)

---

## 11. Docstrings

A **docstring** is a string right after the `def` line that explains what the function does. It is the official documentation.

```python
def bmi(weight_kg, height_m):
    """Return the Body Mass Index.

    Args:
        weight_kg: weight in kilograms.
        height_m: height in metres.

    Returns:
        The BMI rounded to 1 decimal place.
    """
    return round(weight_kg / height_m ** 2, 1)

print(bmi(70, 1.75))      # Output: 22.9
print(bmi.__doc__.splitlines()[0])   # Output: Return the Body Mass Index.
help(bmi)                 # shows the full docstring
```

Tips:
- Use triple quotes `"""..."""`.
- First line: a short summary that starts with a verb ("Return...", "Calculate...").
- VS Code shows the docstring when you hover over the function name.

---

## 12. Functions are first-class objects

In Python, a function is a value like a number or a string. You can:

**Store it in a variable:**

```python
def shout(text):
    return text.upper() + "!"

yell = shout             # no () -> we copy the function, we don't call it
print(yell("hi"))        # Output: HI!
```

**Put it in a list or dict:**

```python
def add(a, b): return a + b
def sub(a, b): return a - b

operations = {"+": add, "-": sub}
print(operations["+"](10, 3))   # Output: 13
print(operations["-"](10, 3))   # Output: 7
```

(Remember the Day 7 calculator `match`? A dict of functions is a cleaner way!)

**Pass it to another function:**

```python
def apply_twice(func, value):
    return func(func(value))

def double(x):
    return x * 2

print(apply_twice(double, 3))   # Output: 12
```

You already did this: `sorted(words, key=len)` — you passed the function `len`!

**Return it from a function** — see the `make_counter` example above. More on Day 12.

---

## 13. Pure functions

A **pure function**:
1. Always returns the **same output for the same input**.
2. Has **no side effects** — it doesn't change anything outside itself (no global changes, no printing, no file writing, no changing its arguments).

```python
# ✅ Pure
def add_tax(price, rate):
    return price * (1 + rate)

# ❌ Impure - depends on and changes global state
total = 0
def add_to_total(x):
    global total
    total += x

# ❌ Impure - changes the list it received
def add_bonus(scores):
    scores.append(10)
    return scores
```

Better pure version:

```python
def with_bonus(scores):
    return scores + [10]      # returns a NEW list, original unchanged
```

Why pure functions are great: easy to **test**, easy to **understand**, no surprises, safe to reuse. Of course real programs need side effects (printing, saving files) — the trick is to keep most of your logic pure and put the side effects in a few clear places.

### Functions can change mutable arguments

```python
def clear_list(items):
    items.clear()

my_list = [1, 2, 3]
clear_list(my_list)
print(my_list)       # Output: []   <- the original list changed!
```

The parameter is a new **label** on the **same** object (aliasing, Day 8). Be careful — and say in the docstring if your function changes its argument.

---

## 14. A complete real-world example

```python
def calculate_invoice(items, *, discount=0.0, tax_rate=0.2):
    """Return (subtotal, discount_amount, tax, total) for a list of (name, price, qty)."""
    subtotal = 0
    for name, price, qty in items:
        subtotal += price * qty
    discount_amount = subtotal * discount
    taxed = subtotal - discount_amount
    tax = taxed * tax_rate
    return subtotal, discount_amount, tax, taxed + tax


order = [("Keyboard", 45.0, 1), ("Mouse", 20.0, 2)]
sub, disc, tax, total = calculate_invoice(order, discount=0.1)
print(f"Subtotal {sub:.2f} | Discount {disc:.2f} | Tax {tax:.2f} | Total {total:.2f}")
# Output: Subtotal 85.00 | Discount 8.50 | Tax 15.30 | Total 91.80
```

---

## ⚠️ Common mistakes

**1. Forgetting to call the function**

```python
# ❌ greet        -> nothing happens
# ✅ greet()
```

**2. Printing instead of returning**

```python
# ❌
def square(x):
    print(x * x)
y = square(4) + 1      # TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'

# ✅
def square(x):
    return x * x
```

**3. Code after `return` never runs**

```python
def f():
    return 1
    print("never printed")   # dead code
```

**4. Mutable default argument**

```python
# ❌ def add_item(item, cart=[]):
# ✅ def add_item(item, cart=None):  then  if cart is None: cart = []
```

**5. Changing a global without `global`** → `UnboundLocalError`. Better: return the new value.

**6. Shadowing built-ins** → don't name variables `list`, `dict`, `sum`, `max`, `input`, `str`...

**7. Wrong argument order** → use keyword arguments when there are many parameters.

---

## 📋 Cheat sheet

```python
def name(param1, param2="default", *args, kw_only, **kwargs):
    """Docstring: one-line summary."""
    return value

def f(pos_only, /, normal, *, kw_only): ...
```

| Concept | Example |
|---|---|
| Define | `def greet(name):` |
| Call | `greet("Ana")` |
| Return value | `return x` (no return → `None`) |
| Return many | `return a, b` → `x, y = f()` |
| Default | `def f(x, n=1):` |
| Safe mutable default | `def f(x, items=None):` |
| Keyword argument | `f(x=1, n=2)` |
| Any positional | `def f(*args):` → tuple |
| Any keyword | `def f(**kwargs):` → dict |
| Spread list | `f(*my_list)` |
| Spread dict | `f(**my_dict)` |
| Keyword-only | `def f(a, *, b):` |
| Positional-only | `def f(a, /, b):` |
| Scope order | Local → Enclosing → Global → Built-in |
| Change global | `global x` (avoid) |
| Change enclosing | `nonlocal x` |
| Docstring | `"""Summary."""`, `help(f)`, `f.__doc__` |
| Function as value | `g = f`, `{"add": add}`, `apply(f, x)` |

---

## 💼 Interview questions

**Q1. What's the difference between a parameter and an argument?**
A: A parameter is the name in the function definition (`def f(x)` → `x`). An argument is the actual value passed when calling (`f(5)` → `5`).

**Q2. What does a function return if it has no `return` statement?**
A: `None`.

**Q3. Explain the mutable default argument problem.**
A: Default values are evaluated once, when the function is defined. A mutable default like `[]` is shared by all calls, so changes from one call appear in the next. Use `None` as the default and create a new object inside the function.

**Q4. What are `*args` and `**kwargs`?**
A: `*args` collects extra positional arguments into a tuple; `**kwargs` collects extra keyword arguments into a dict. They let a function accept a variable number of arguments. The same `*` / `**` syntax at a call site unpacks a list / dict into arguments.

**Q5. Explain the LEGB rule.**
A: The order Python uses to find a name: Local, Enclosing function, Global (module), Built-in. The first match wins. `global` and `nonlocal` let you assign to a name in the global or enclosing scope.

**Q6. What does "functions are first-class objects" mean?**
A: Functions are values: they can be assigned to variables, stored in data structures, passed as arguments and returned from other functions. This enables callbacks, `key=` functions, closures and decorators.

---

## ✅ Checklist before moving on

- [ ] I can explain why functions are useful (DRY, readable, testable).
- [ ] I can define and call a function with parameters.
- [ ] I know the difference between `print` and `return`.
- [ ] I can return multiple values and unpack them.
- [ ] I can use default parameters and I can explain the mutable default trap.
- [ ] I can call functions with keyword arguments.
- [ ] I can write functions with `*args` and `**kwargs`, and spread with `*` / `**`.
- [ ] I know what `*` and `/` mean in a parameter list.
- [ ] I can explain LEGB, `global` and `nonlocal`.
- [ ] I write a docstring for my functions.
- [ ] I can store functions in a dict and pass them to other functions.
- [ ] I can tell if a function is pure or not.
- [ ] I finished the exercises and compared with the solutions.

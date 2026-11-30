# Day 12 — Advanced Functions

**Date:** Saturday 12 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Write small anonymous functions with **`lambda`**.
- Use **`sorted()`, `min()`, `max()` with `key=`** to sort and pick by any rule.
- Transform and filter data with **`map()`** and **`filter()`**.
- Combine values with **`functools.reduce()`**.
- Check conditions on many items with **`any()`** and **`all()`**.
- Understand **recursion**: base case, recursive case, the call stack, the recursion limit.
- Write classic recursive functions: factorial, Fibonacci, sum of digits, nested lists.
- Understand **closures** and functions that **return functions**.
- Understand **higher-order functions** — the foundation for decorators (Day 22).

---

## 1. `lambda` — small anonymous functions

A `lambda` is a tiny function written in **one line**, without a name and without `def`.

```python
def double(x):
    return x * 2

double_l = lambda x: x * 2      # the same thing

print(double(5), double_l(5))   # Output: 10 10
```

Syntax: `lambda parameters: expression`

- No `return` keyword — the expression **is** the return value.
- Only **one expression** — no `if` blocks, no loops, no assignments.
- You can use a conditional expression: `lambda n: "even" if n % 2 == 0 else "odd"`.

```python
add = lambda a, b: a + b
print(add(2, 3))                          # Output: 5

parity = lambda n: "even" if n % 2 == 0 else "odd"
print(parity(7))                          # Output: odd
```

Analogy: `def` is like writing a recipe in your cookbook (with a title, to use many times). `lambda` is a **sticky note** with one quick instruction that you use once and throw away.

**When to use lambda?** Mostly as a short argument to another function (`key=`, `map`, `filter`). If you give a lambda a name (`add = lambda ...`), just use `def` instead — it's clearer, and the style guide (PEP 8) recommends it.

---

## 2. `sorted()`, `min()`, `max()` with `key=`

`key=` takes a **function**. Python calls it on every item and compares the **results** instead of the items themselves.

```python
words = ["banana", "Kiwi", "apple", "fig"]

print(sorted(words))                       # Output: ['Kiwi', 'apple', 'banana', 'fig']
print(sorted(words, key=str.lower))        # Output: ['apple', 'banana', 'fig', 'Kiwi']
print(sorted(words, key=len))              # Output: ['fig', 'Kiwi', 'apple', 'banana']
print(sorted(words, key=len, reverse=True))  # Output: ['banana', 'apple', 'Kiwi', 'fig']
```

With `lambda` you can sort by **anything**:

```python
students = [("Ana", 91), ("Ben", 78), ("Cy", 85)]
print(sorted(students, key=lambda s: s[1]))
# Output: [('Ben', 78), ('Cy', 85), ('Ana', 91)]

products = [
    {"name": "Laptop", "price": 899},
    {"name": "Mouse", "price": 25},
    {"name": "Monitor", "price": 199},
]
cheapest = min(products, key=lambda p: p["price"])
print(cheapest["name"])                    # Output: Mouse
by_price = sorted(products, key=lambda p: p["price"], reverse=True)
print([p["name"] for p in by_price])       # Output: ['Laptop', 'Monitor', 'Mouse']
```

(The `[p["name"] for p in by_price]` is a **list comprehension** — tomorrow's topic. For now read it as "the name of every p".)

### Sorting by two things

Return a **tuple** from the key. Python compares the first item, and if equal, the second:

```python
people = [("Ana", 30), ("Ben", 25), ("Cy", 30), ("Al", 25)]
print(sorted(people, key=lambda p: (p[1], p[0])))
# Output: [('Al', 25), ('Ben', 25), ('Ana', 30), ('Cy', 30)]

# age high-to-low, then name A-Z: use a minus sign on the number
print(sorted(people, key=lambda p: (-p[1], p[0])))
# Output: [('Ana', 30), ('Cy', 30), ('Al', 25), ('Ben', 25)]
```

Python's sort is **stable**: items with equal keys keep their original order.

---

## 3. `map()` — apply a function to every item

`map(function, iterable)` calls the function on each item. It returns a **map object** (lazy — it computes values only when you ask), so wrap it in `list()` to see the results.

```python
prices = [10, 25, 40]
with_tax = list(map(lambda p: p * 1.2, prices))
print(with_tax)                            # Output: [12.0, 30.0, 48.0]

text_numbers = ["3", "7", "12"]
numbers = list(map(int, text_numbers))     # pass a built-in function directly
print(numbers)                             # Output: [3, 7, 12]

names = ["  ana ", "BEN", "cy  "]
print(list(map(str.title, map(str.strip, names))))  # Output: ['Ana', 'Ben', 'Cy']
```

Real-world one-liner: read numbers typed by the user:

```python
# "4 8 15" -> [4, 8, 15]
values = list(map(int, "4 8 15".split()))
```

`map` with two lists:

```python
print(list(map(lambda a, b: a * b, [1, 2, 3], [10, 20, 30])))
# Output: [10, 40, 90]
```

---

## 4. `filter()` — keep only some items

`filter(function, iterable)` keeps the items for which the function returns **True** (truthy).

```python
numbers = [5, 12, 7, 20, 3, 18]
big = list(filter(lambda n: n > 10, numbers))
print(big)                                 # Output: [12, 20, 18]

evens = list(filter(lambda n: n % 2 == 0, numbers))
print(evens)                               # Output: [12, 20, 18]

words = ["hello", "", "world", "", "!"]
print(list(filter(None, words)))           # Output: ['hello', 'world', '!']
# filter(None, ...) keeps the truthy items -> removes empty strings
```

`map` + `filter` together:

```python
orders = [120, 45, 300, 80]
big_with_tax = list(map(lambda x: x * 1.2, filter(lambda x: x >= 100, orders)))
print(big_with_tax)                        # Output: [144.0, 360.0]
```

> 💡 Tomorrow you'll learn **list comprehensions**, which are usually more "Pythonic" than `map`/`filter` with a lambda:
> `[x * 1.2 for x in orders if x >= 100]`. But you **must** know `map` and `filter` — you'll see them in other people's code, and in interviews.

---

## 5. `reduce()` — combine all items into one value

`reduce` lives in the `functools` module. It takes a function of **two** arguments and "folds" the list from left to right.

```python
from functools import reduce

nums = [1, 2, 3, 4]
total = reduce(lambda acc, x: acc + x, nums)
print(total)          # Output: 10
```

How it works step by step:

```
acc = 1 (first item)
acc = 1 + 2 = 3
acc = 3 + 3 = 6
acc = 6 + 4 = 10
```

With a starting value (the third argument) — safe for empty lists:

```python
product = reduce(lambda acc, x: acc * x, nums, 1)
print(product)                                     # Output: 24
print(reduce(lambda acc, x: acc + x, [], 0))       # Output: 0

longest = reduce(lambda a, b: a if len(a) >= len(b) else b, ["hi", "hello", "hey"])
print(longest)                                     # Output: hello
```

> For simple cases, built-ins are clearer: `sum(nums)`, `max(words, key=len)`, `math.prod(nums)`. Use `reduce` when there is no built-in for your rule.

---

## 6. `any()` and `all()`

- `any(iterable)` → `True` if **at least one** item is truthy.
- `all(iterable)` → `True` if **every** item is truthy.

```python
print(any([False, False, True]))   # Output: True
print(all([True, True, False]))    # Output: False
print(any([]))                     # Output: False   (nothing is true)
print(all([]))                     # Output: True    (nothing is false!)
```

They are very useful with `map` (or comprehensions):

```python
scores = [72, 88, 95, 60]
print(all(map(lambda s: s >= 50, scores)))     # Output: True   (everyone passed)
print(any(map(lambda s: s >= 90, scores)))     # Output: True   (someone got an A)

password = "Secret2026"
has_digit = any(map(str.isdigit, password))
has_upper = any(map(str.isupper, password))
print(has_digit and has_upper)                  # Output: True
```

They **stop early** ("short-circuit"): `any` stops at the first `True`, `all` stops at the first `False`.

---

## 7. Recursion — a function that calls itself

Analogy: **Russian dolls (matryoshka)**. To find the smallest doll, you open a doll, and inside is a smaller doll — you do the **same thing** again, until you reach the smallest one that **doesn't open**.

Every recursive function needs two parts:
1. **Base case** — the simplest situation, where the function returns an answer **without** calling itself. (The smallest doll.)
2. **Recursive case** — the function calls itself with a **smaller** problem, moving towards the base case.

### Countdown

```python
def countdown(n):
    if n == 0:              # base case
        print("Liftoff!")
        return
    print(n)
    countdown(n - 1)        # recursive case: smaller problem

countdown(3)
# 3
# 2
# 1
# Liftoff!
```

### Factorial

`5! = 5 × 4 × 3 × 2 × 1 = 120`. Notice: `5! = 5 × 4!`.

```python
def factorial(n):
    if n <= 1:                      # base case: 0! = 1! = 1
        return 1
    return n * factorial(n - 1)     # n! = n * (n-1)!

print(factorial(5))     # Output: 120
```

What happens (the **call stack**):

```
factorial(5)
= 5 * factorial(4)
= 5 * (4 * factorial(3))
= 5 * (4 * (3 * factorial(2)))
= 5 * (4 * (3 * (2 * factorial(1))))
= 5 * (4 * (3 * (2 * 1)))          <- base case reached, now multiply back
= 120
```

Each call waits on a "stack" (like a pile of plates) until the call above it finishes.

### Sum of digits

```python
def sum_digits(n):
    if n < 10:                          # base case: one digit
        return n
    return n % 10 + sum_digits(n // 10) # last digit + sum of the rest

print(sum_digits(4096))   # Output: 19   (4 + 0 + 9 + 6)
```

### Fibonacci

`0, 1, 1, 2, 3, 5, 8, 13, ...` — each number is the sum of the two before it.

```python
def fib(n):
    if n < 2:                           # base cases: fib(0)=0, fib(1)=1
        return n
    return fib(n - 1) + fib(n - 2)

print(list(map(fib, range(10))))        # Output: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

⚠️ This version is **very slow** for big `n` — it calculates the same values again and again (`fib(30)` makes about **2.7 million** calls!). Two fixes:

**Fix 1: remember results (memoization) with `functools.cache`:**

```python
from functools import cache

@cache                     # "@" is a decorator - you'll learn how it works on Day 22
def fast_fib(n):
    if n < 2:
        return n
    return fast_fib(n - 1) + fast_fib(n - 2)

print(fast_fib(100))       # Output: 354224848179261915075  (instantly)
```

**Fix 2: a simple loop (iterative):**

```python
def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

### Where recursion really shines: nested structures

When data has an unknown depth (folders inside folders, comments with replies, JSON), recursion is natural:

```python
def deep_sum(items):
    total = 0
    for item in items:
        if isinstance(item, list):
            total += deep_sum(item)     # a list inside? solve it the same way
        else:
            total += item
    return total

print(deep_sum([1, [2, 3], [4, [5, [6]]]]))   # Output: 21
```

`isinstance(x, list)` checks if `x` is a list.

### The recursion limit

Python stops very deep recursion to protect memory. The default limit is about **1000** calls.

```python
import sys
print(sys.getrecursionlimit())   # Output: 1000

def no_base_case(n):
    return no_base_case(n + 1)   # never stops!

no_base_case(1)
# RecursionError: maximum recursion depth exceeded
```

- A `RecursionError` usually means you **forgot the base case** or the problem doesn't get smaller.
- You *can* raise the limit with `sys.setrecursionlimit(...)`, but usually the better answer is a **loop**.
- Python does **not** optimise tail recursion. For simple counting problems, prefer loops.

### Recursion vs loop

| | Recursion | Loop |
|---|---|---|
| Good for | trees, nested data, divide-and-conquer | simple repetition |
| Readability | very clear for "self-similar" problems | clear for counting |
| Memory | each call uses stack space | constant |
| Limit | ~1000 deep | none |

---

## 8. Higher-order functions

A **higher-order function** is a function that **takes** a function as an argument, or **returns** a function (or both). You've already used several: `map`, `filter`, `sorted(key=...)`, `reduce`.

Write your own:

```python
def apply_to_all(func, items):
    result = []
    for item in items:
        result.append(func(item))
    return result

print(apply_to_all(str.upper, ["a", "b"]))       # Output: ['A', 'B']
print(apply_to_all(lambda x: x ** 2, [1, 2, 3])) # Output: [1, 4, 9]
```

Real world: a **retry** helper, an **event handler** ("when the button is clicked, call this function"), a **callback**.

```python
def repeat(func, times):
    for _ in range(times):
        func()

repeat(lambda: print("Hi!"), 3)
# Hi!
# Hi!
# Hi!
```

---

## 9. Functions that return functions

A function can **build** and return a new function.

```python
def make_multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply             # return the function itself (no parentheses!)

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(10), triple(10))   # Output: 20 30
```

Analogy: `make_multiplier` is a **factory**. You order "a machine that multiplies by 3", and the factory gives you that machine. Each machine remembers its own setting.

---

## 10. Closures

How does `triple` still know `factor = 3` after `make_multiplier` has finished? Because of a **closure**.

A **closure** is an inner function that **remembers the variables** from the enclosing function, even after the outer function has returned.

```python
print(triple.__closure__[0].cell_contents)    # Output: 3   (the remembered value)
```

Analogy: a **backpack**. When the inner function leaves the outer function, it packs the variables it needs into a backpack and carries them everywhere.

### Closures with state (`nonlocal`)

```python
def make_counter(start=0):
    count = start
    def counter():
        nonlocal count       # we want to CHANGE the remembered variable
        count += 1
        return count
    return counter

clicks = make_counter()
views = make_counter(100)
print(clicks(), clicks(), clicks())   # Output: 1 2 3
print(views())                        # Output: 101   (separate backpack!)
```

### Real-world closure: a price formatter

```python
def make_formatter(currency, decimals=2):
    def fmt(amount):
        return f"{amount:,.{decimals}f} {currency}"
    return fmt

eur = make_formatter("EUR")
yen = make_formatter("JPY", 0)
print(eur(1234.5))    # Output: 1,234.50 EUR
print(yen(98000))     # Output: 98,000 JPY
```

### ⚠️ The late-binding trap in loops

```python
funcs = []
for i in range(3):
    funcs.append(lambda: i)
print(list(map(lambda f: f(), funcs)))   # Output: [2, 2, 2]   <- not [0, 1, 2]!
```

The lambdas remember the **variable** `i`, not its value at that moment. When they run, `i` is already 2.
Fix: capture the current value with a default argument:

```python
funcs = []
for i in range(3):
    funcs.append(lambda i=i: i)
print(list(map(lambda f: f(), funcs)))   # Output: [0, 1, 2]
```

---

## 11. Preparing for decorators (Day 22)

Put everything together: a function that **takes** a function and **returns a new function** that adds some behaviour. That's exactly what a **decorator** is.

```python
def shout(func):
    def wrapper(text):
        result = func(text)
        return result.upper() + "!!!"
    return wrapper

def greet(name):
    return f"hello {name}"

loud_greet = shout(greet)     # wrap the original function
print(greet("ana"))           # Output: hello ana
print(loud_greet("ana"))      # Output: HELLO ANA!!!
```

Another example — counting how many times a function is called:

```python
def count_calls(func):
    calls = 0
    def wrapper(*args, **kwargs):
        nonlocal calls
        calls += 1
        print(f"call #{calls} of {func.__name__}")
        return func(*args, **kwargs)     # pass ALL arguments through
    return wrapper

def add(a, b):
    return a + b

add = count_calls(add)
print(add(2, 3))
# call #1 of add
# 5
```

On Day 22 you'll see that `@count_calls` above `def add` is just a short way to write `add = count_calls(add)`.

---

## ⚠️ Common mistakes

**1. Forgetting `list()` around `map`/`filter`**

```python
# ❌ print(map(int, ["1", "2"]))      -> <map object at 0x...>
# ✅ print(list(map(int, ["1", "2"]))) -> [1, 2]
```

**2. A map/filter object can be used only ONCE**

```python
m = map(int, ["1", "2"])
print(list(m))   # [1, 2]
print(list(m))   # []   <- already used up!
```

**3. Calling the key function instead of passing it**

```python
# ❌ sorted(words, key=len())   -> TypeError
# ✅ sorted(words, key=len)
```

**4. Recursion without a base case (or one that is never reached)**

```python
# ❌
def countdown(n):
    print(n)
    countdown(n - 1)          # RecursionError

# ✅
def countdown(n):
    if n < 0:
        return
    print(n)
    countdown(n - 1)
```

**5. Forgetting to `return` the recursive result**

```python
# ❌
def factorial(n):
    if n <= 1:
        return 1
    n * factorial(n - 1)      # result is thrown away -> returns None

# ✅
    return n * factorial(n - 1)
```

**6. Returning `inner()` instead of `inner`**

```python
# ❌ return multiply(x)   -> returns a value (and x doesn't exist!)
# ✅ return multiply      -> returns the function
```

**7. Long, complicated lambdas** → use `def` with a good name.

**8. Late binding in loops** → use `lambda i=i: ...`.

---

## 📋 Cheat sheet

| Tool | Example | Result |
|---|---|---|
| `lambda` | `lambda x: x * 2` | anonymous function |
| Sort by rule | `sorted(items, key=lambda x: x[1])` | new sorted list |
| Two-level sort | `key=lambda p: (-p.score, p.name)` | desc score, asc name |
| Min / max by rule | `max(items, key=len)` | one item |
| Transform | `list(map(func, items))` | new values |
| Keep some | `list(filter(func, items))` | items where func is True |
| Remove falsy | `list(filter(None, items))` | no `""`, `0`, `None` |
| Combine | `reduce(func, items, start)` | one value |
| At least one | `any(iterable)` | bool |
| Every one | `all(iterable)` | bool |
| Recursion | base case + smaller recursive call | |
| Memoize | `@functools.cache` | fast recursion |
| Limit | `sys.getrecursionlimit()` | ~1000 |
| Higher-order | function in / function out | |
| Closure | inner function + remembered variables | |
| Change closure var | `nonlocal x` | |
| Wrapper | `def wrapper(*args, **kwargs): return func(*args, **kwargs)` | decorator base |

---

## 💼 Interview questions

**Q1. What is a lambda and what are its limitations?**
A: An anonymous, one-expression function: `lambda args: expression`. It can't contain statements (no loops, assignments, multiple lines) and has no name in tracebacks. Use it for short throwaway functions, typically as a `key=` or `map`/`filter` argument.

**Q2. What's the difference between `map` and `filter`?**
A: `map(f, items)` returns `f(item)` for **every** item (same count, transformed values). `filter(f, items)` returns the **original** items for which `f(item)` is truthy (possibly fewer items). Both return lazy iterators in Python 3.

**Q3. What are the two essential parts of a recursive function?**
A: A **base case** that returns without recursing, and a **recursive case** that calls the function on a smaller problem that moves toward the base case. Without a reachable base case you get a `RecursionError`.

**Q4. Why is naive recursive Fibonacci slow, and how do you fix it?**
A: It recomputes the same subproblems many times — exponential time, O(2ⁿ). Fix with memoization (`@functools.cache`) or an iterative loop, both O(n).

**Q5. What is a closure?**
A: An inner function that remembers variables from its enclosing scope after the outer function has returned. Used for function factories, keeping private state, and decorators. `nonlocal` is needed to reassign those variables.

**Q6. What do `any([])` and `all([])` return?**
A: `any([])` is `False` (no item is true) and `all([])` is `True` (no item is false — "vacuous truth").

---

## ✅ Checklist before moving on

- [ ] I can write a lambda and know when `def` is better.
- [ ] I can sort a list of tuples/dicts by any field with `key=`, including two-level sorting.
- [ ] I can use `min`/`max` with `key=`.
- [ ] I can use `map` and `filter` and I remember to wrap them in `list()`.
- [ ] I can use `reduce` with a start value.
- [ ] I can use `any` and `all`, and I know what they return for an empty list.
- [ ] I can explain base case and recursive case, and draw the call stack of `factorial(4)`.
- [ ] I wrote factorial, Fibonacci and sum of digits recursively.
- [ ] I know what `RecursionError` means and how to fix it.
- [ ] I can write a function that returns a function, and explain closures.
- [ ] I can write a simple "wrapper" function (decorator preview).
- [ ] I finished the exercises and compared with the solutions.

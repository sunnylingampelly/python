# Day 13 — Comprehensions and Generator Basics

**Date:** Sunday 13 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

By the end of today you will be able to:

- Build lists, dicts and sets in **one line** with comprehensions
- Filter items with `if` inside a comprehension
- Use an `if / else` **expression** to change items inside a comprehension
- Write nested comprehensions (flatten a list of lists, transpose a matrix)
- Know when a comprehension is **too clever** and a normal loop is better
- Use **generator expressions** to save memory
- Write simple **generator functions** with `yield`
- Explain **lazy evaluation** and compare memory with `sys.getsizeof`

---

## 1. Why comprehensions?

Very often we write this pattern:

```python
squares = []
for n in range(1, 6):
    squares.append(n * n)
print(squares)   # [1, 4, 9, 16, 25]
```

Three lines: make an empty list, loop, append. Python has a shorter way:

```python
squares = [n * n for n in range(1, 6)]
print(squares)   # [1, 4, 9, 16, 25]
```

This is a **list comprehension**. Read it from the middle:

> "For each `n` in `range(1, 6)`, put `n * n` into a new list."

**Analogy:** A comprehension is like a factory conveyor belt. Items come in from the right
(`for n in ...`), a machine changes each item (`n * n`), and the result drops into a box (`[ ]`).

### The general shape

```
[ expression   for item in iterable ]
   what to put   where items come from
```

More examples:

```python
names = ["ana", "bob", "chen"]
upper = [name.upper() for name in names]
print(upper)          # ['ANA', 'BOB', 'CHEN']

lengths = [len(name) for name in names]
print(lengths)        # [3, 3, 4]

prices = ["10.5", "3", "7.25"]
numbers = [float(p) for p in prices]
print(numbers)        # [10.5, 3.0, 7.25]
```

Comprehensions are also usually a little **faster** than a loop with `.append()`, because
Python does not need to look up `.append` on every step.

---

## 2. Filtering with `if` (at the end)

Add an `if` **at the end** to keep only some items:

```python
nums = [5, 12, 7, 20, 3, 18]
big = [n for n in nums if n > 10]
print(big)            # [12, 20, 18]

words = ["apple", "", "kiwi", "", "mango"]
non_empty = [w for w in words if w]
print(non_empty)      # ['apple', 'kiwi', 'mango']
```

Read it as: "Give me `n`, for each `n` in `nums`, **only if** `n > 10`."

The filter `if` **removes** items. The result can be shorter than the input.

You can use more than one condition:

```python
evens_over_10 = [n for n in nums if n > 10 if n % 2 == 0]
# same as: if n > 10 and n % 2 == 0
print(evens_over_10)  # [12, 20, 18]
```

(Using `and` is clearer than two `if`s.)

---

## 3. Changing items with `if / else` (at the front)

Sometimes you want to keep **every** item but change it depending on a condition. Then the
`if / else` goes **at the front**, as part of the expression:

```python
nums = [5, 12, 7, 20]
labels = ["big" if n > 10 else "small" for n in nums]
print(labels)         # ['small', 'big', 'small', 'big']
```

This uses the **conditional expression** `A if condition else B` (you may know it as a
"ternary"). It works anywhere in Python:

```python
age = 20
status = "adult" if age >= 18 else "child"
print(status)         # adult
```

### Filter vs if-else — the key difference

| Where | Syntax | What it does | Length of result |
|---|---|---|---|
| End | `[x for x in data if cond]` | **Keeps or drops** items | Can be shorter |
| Front | `[a if cond else b for x in data]` | **Changes** every item | Same length |

You can combine both:

```python
scores = [45, 90, None, 72, None, 30]
result = ["pass" if s >= 50 else "fail" for s in scores if s is not None]
print(result)         # ['fail', 'pass', 'pass', 'fail']
```

---

## 4. Dict comprehensions

Same idea, but with curly braces and `key: value`:

```python
names = ["ana", "bob", "chen"]
name_lengths = {name: len(name) for name in names}
print(name_lengths)   # {'ana': 3, 'bob': 3, 'chen': 4}
```

Real-world uses:

```python
# Apply a 10% discount to every price
prices = {"apple": 1.20, "bread": 2.50, "milk": 0.99}
sale = {item: round(p * 0.9, 2) for item, p in prices.items()}
print(sale)           # {'apple': 1.08, 'bread': 2.25, 'milk': 0.89}

# Keep only students who passed
grades = {"Ana": 85, "Bob": 42, "Chen": 67}
passed = {name: g for name, g in grades.items() if g >= 50}
print(passed)         # {'Ana': 85, 'Chen': 67}

# Swap keys and values
codes = {"US": "United States", "IN": "India"}
reverse = {country: code for code, country in codes.items()}
print(reverse)        # {'United States': 'US', 'India': 'IN'}

# Build a dict from two lists with zip
keys = ["name", "age", "city"]
values = ["Ravi", 28, "Pune"]
person = {k: v for k, v in zip(keys, values)}
print(person)         # {'name': 'Ravi', 'age': 28, 'city': 'Pune'}
```

(For the last one, `dict(zip(keys, values))` is even shorter.)

---

## 5. Set comprehensions

Curly braces **without** a colon make a **set** (no duplicates, no order):

```python
emails = ["a@x.com", "b@y.com", "c@x.com", "d@z.com"]
domains = {e.split("@")[1] for e in emails}
print(domains)        # {'x.com', 'y.com', 'z.com'}  (order may differ)

words = ["Hello", "hello", "HELLO", "world"]
unique_lower = {w.lower() for w in words}
print(unique_lower)   # {'hello', 'world'}
```

⚠️ `{}` alone is an **empty dict**, not an empty set. Use `set()` for an empty set.

### Quick summary of brackets

| Brackets | Inside | Result |
|---|---|---|
| `[ ... ]` | `x for x in ...` | list |
| `{ ... }` | `k: v for ...` | dict |
| `{ ... }` | `x for x in ...` | set |
| `( ... )` | `x for x in ...` | **generator** (see section 8) |

There is **no tuple comprehension**. `(x for x in ...)` is a generator. If you want a tuple,
write `tuple(x for x in ...)`.

---

## 6. Nested comprehensions

A comprehension can have **more than one `for`**. The order of the `for`s is the **same order
as in normal nested loops**.

### Flatten a list of lists

```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Normal loops:
flat = []
for row in matrix:
    for x in row:
        flat.append(x)

# Comprehension (same order: outer loop first, inner loop second):
flat = [x for row in matrix for x in row]
print(flat)           # [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

**Trick to remember:** write the normal loops, then copy the `for` lines **in the same order**
after the expression.

### All pairs (like a multiplication table)

```python
pairs = [(a, b) for a in [1, 2] for b in ["x", "y"]]
print(pairs)          # [(1, 'x'), (1, 'y'), (2, 'x'), (2, 'y')]
```

### A comprehension inside a comprehension (builds a list of lists)

```python
table = [[row * col for col in range(1, 4)] for row in range(1, 4)]
print(table)          # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
```

Here the **inner** comprehension makes one row; the **outer** one repeats it for each row.

### Matrix transpose (rows become columns)

```python
matrix = [[1, 2, 3],
          [4, 5, 6]]
transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print(transposed)     # [[1, 4], [2, 5], [3, 6]]

# Pythonic shortcut using zip and *:
print([list(col) for col in zip(*matrix)])   # [[1, 4], [2, 5], [3, 6]]
```

---

## 7. Readability limits — when NOT to use a comprehension

Comprehensions are great for **simple** transformations. They become bad when:

1. **They are too long or too nested.** If you need to read it three times, use a loop.

   ```python
   # ❌ Hard to read
   result = [x * y for x in range(10) if x % 2 for y in range(x) if y > 2 if x * y < 40]
   ```

2. **You need side effects** (printing, saving to a file, appending to another list).
   A comprehension is for **building a new collection**, not for running actions.

   ```python
   # ❌ Wrong use: makes a useless list of None values
   [print(name) for name in names]

   # ✅ Right
   for name in names:
       print(name)
   ```

3. **You need `try/except`, `break`, or several steps per item.** You cannot put those inside.

4. **You don't need the list at all.** For a total, use `sum(...)` with a generator expression
   instead of building a list first.

**Rule of thumb:** If it fits on one line (≈ 80 characters) and reads like English, use a
comprehension. Otherwise, use a normal `for` loop. Clear code beats clever code.

---

## 8. Generator expressions

Change the square brackets to round brackets:

```python
squares_list = [n * n for n in range(5)]   # a list: all values made NOW
squares_gen  = (n * n for n in range(5))   # a generator: values made LATER, one by one

print(squares_list)   # [0, 1, 4, 9, 16]
print(squares_gen)    # <generator object <genexpr> at 0x...>
```

A generator does **not** store all the values. It remembers **how** to make the next value
and makes it only when you ask.

```python
gen = (n * n for n in range(5))
print(next(gen))      # 0
print(next(gen))      # 1
print(list(gen))      # [4, 9, 16]   (the rest)
print(list(gen))      # []           (empty! a generator is used up after one pass)
```

**Analogy:** A list is a **printed book** — all pages exist at once and take space on your shelf.
A generator is a **storyteller** — they tell you the next sentence only when you ask, and once the
story is told, it's over.

### Passing generators straight to functions

When a generator is the only argument, you can drop the extra brackets:

```python
total = sum(n * n for n in range(1, 101))
print(total)          # 338350

words = ["python", "is", "fun"]
print(any(len(w) > 5 for w in words))   # True
print(all(len(w) > 1 for w in words))   # True
print(max(len(w) for w in words))       # 6
print(", ".join(w.upper() for w in words))  # PYTHON, IS, FUN
```

---

## 9. Generator functions with `yield`

A normal function uses `return` and finishes. A **generator function** uses `yield`: it gives
back one value, **pauses**, and continues from the same place next time.

```python
def count_up_to(limit):
    n = 1
    while n <= limit:
        yield n          # give n back and pause here
        n += 1           # continue from here on the next call

counter = count_up_to(3)
print(next(counter))  # 1
print(next(counter))  # 2
print(next(counter))  # 3
# next(counter) now raises StopIteration — no more values
```

Usually you just loop over it (the `for` loop handles `StopIteration` for you):

```python
for number in count_up_to(5):
    print(number, end=" ")
# 1 2 3 4 5
```

### What happens step by step

1. Calling `count_up_to(3)` does **not** run the code. It returns a generator object.
2. `next()` runs the code until the first `yield`, returns that value and **pauses**.
3. The next `next()` resumes right after the `yield`, keeping all local variables.
4. When the function ends, the generator raises `StopIteration`.

### Real-world style examples

```python
def even_numbers(limit):
    for n in range(0, limit + 1, 2):
        yield n

print(list(even_numbers(10)))   # [0, 2, 4, 6, 8, 10]

def fibonacci():
    a, b = 0, 1
    while True:              # infinite! that's OK for a generator
        yield a
        a, b = b, a + b

fib = fibonacci()
first_ten = [next(fib) for _ in range(10)]
print(first_ten)      # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

def read_in_chunks(items, size):
    """Give items back in groups of `size` (useful for batches of work)."""
    for i in range(0, len(items), size):
        yield items[i:i + size]

for batch in read_in_chunks(list(range(1, 8)), 3):
    print(batch)
# [1, 2, 3]
# [4, 5, 6]
# [7]
```

An **infinite** list is impossible (no memory is big enough), but an infinite generator is fine,
because it only makes values when asked.

(Day 23 goes much deeper into iterators and generators.)

---

## 10. Lazy evaluation and memory

**Lazy** means "do the work only when needed". **Eager** means "do all the work now".

- A list comprehension is **eager**: all values are built and stored in memory.
- A generator is **lazy**: one value at a time.

Let's measure it with `sys.getsizeof`, which tells how many bytes an object uses:

```python
import sys

big_list = [n for n in range(1_000_000)]
big_gen  = (n for n in range(1_000_000))

print(sys.getsizeof(big_list))   # about 8_000_000+ bytes (≈ 8 MB)
print(sys.getsizeof(big_gen))    # about 200 bytes  (tiny, and does not grow!)
```

(Exact numbers depend on your Python version and computer. `getsizeof` on the list does not even
count the integer objects inside, so the real list uses even more.)

The generator stays about 200 bytes whether it will produce 10 values or 10 billion. Note: for a
**tiny** list (say 5 items), the list can actually be *smaller* than a generator object. The memory
win of generators shows up with **big** data.

### When to use which?

| Use a **list** when… | Use a **generator** when… |
|---|---|
| You need to loop over it more than once | You loop over it only once |
| You need `len()`, indexing `[i]`, or slicing | You just need to process items one by one |
| The data is small | The data is big or infinite |
| You want to print or show all of it | You pass it to `sum`, `max`, `any`, `"".join` … |

---

## ⚠️ Common mistakes

**1. Putting `else` at the end (filter position)**
```python
# ❌ SyntaxError
[x for x in nums if x > 0 else 0]
# ✅ if/else expression goes at the FRONT
[x if x > 0 else 0 for x in nums]
```

**2. Wrong order in nested comprehensions**
```python
matrix = [[1, 2], [3, 4]]
# ❌ NameError: name 'row' is not defined
[x for x in row for row in matrix]
# ✅ Outer loop first, like normal loops
[x for row in matrix for x in row]
```

**3. Using a generator twice**
```python
gen = (x * 2 for x in range(3))
print(sum(gen))   # 6
print(sum(gen))   # 0   ← already used up!
# ✅ Use a list if you need the values more than once
```

**4. Expecting `(...)` to make a tuple**
```python
t = (x for x in range(3))       # ❌ generator, not tuple
t = tuple(x for x in range(3))  # ✅ (0, 1, 2)
```

**5. Using a comprehension only for side effects**
```python
[print(x) for x in items]       # ❌ builds a list of None
for x in items: print(x)        # ✅
```

**6. `{}` is not an empty set**
```python
s = {}           # ❌ this is a dict
s = set()        # ✅ empty set
```

**7. Calling `len()` on a generator**
```python
gen = (x for x in range(10))
len(gen)         # ❌ TypeError: object of type 'generator' has no len()
```

---

## 📋 Cheat sheet

```python
# List comprehension
[expr for x in data]
[expr for x in data if cond]                 # filter
[a if cond else b for x in data]             # change every item
[expr for row in matrix for x in row]        # flatten (outer loop first)
[[expr for c in cols] for r in rows]         # list of lists

# Dict comprehension
{k: v for k, v in d.items()}
{k: v for k, v in d.items() if cond}
{v: k for k, v in d.items()}                 # swap keys and values

# Set comprehension
{expr for x in data}

# Generator expression (lazy)
(expr for x in data)
sum(x * x for x in data)                     # no extra brackets needed
any(cond for x in data) / all(...)

# Generator function
def gen(n):
    for i in range(n):
        yield i
next(g)                                      # get next value
list(g)                                      # get all remaining values

# Memory
import sys
sys.getsizeof(obj)                           # size in bytes
```

---

## 💼 Interview questions

**Q1. What is a list comprehension and why use it?**
A short way to build a new list from an iterable in one expression:
`[expr for item in iterable if cond]`. It is shorter, often more readable, and usually a bit
faster than a `for` loop with `.append()`.

**Q2. What is the difference between `[x for x in data if c]` and `[a if c else b for x in data]`?**
The first is a **filter**: it keeps only items where `c` is true, so the result can be shorter.
The second is a **conditional expression**: every item is kept but turned into `a` or `b`, so the
result has the same length.

**Q3. What is the difference between a list comprehension and a generator expression?**
A list comprehension (`[...]`) builds the whole list in memory right away (eager). A generator
expression (`(...)`) produces items one at a time when asked (lazy). Generators use very little
memory but can only be iterated once and don't support `len()` or indexing.

**Q4. What does `yield` do?**
`yield` turns a function into a generator function. Each time a value is requested, the function
runs until `yield`, returns the value, and pauses, keeping its local variables. The next request
continues from where it paused. When the function ends, `StopIteration` is raised.

**Q5. When would you NOT use a comprehension?**
When the logic is complex (many conditions or nested loops), when you need side effects
(printing, writing files), when you need `try/except` or `break`, or when you don't need the
resulting collection at all.

**Q6. How do you flatten a list of lists with a comprehension?**
`[x for sub in nested for x in sub]` — the `for` clauses are in the same order as normal nested
loops (outer first).

---

## ✅ Checklist before moving on

- [ ] I can rewrite a `for` + `append` loop as a list comprehension
- [ ] I know where the filter `if` goes (end) and where `if/else` goes (front)
- [ ] I can write dict and set comprehensions
- [ ] I can flatten a list of lists and transpose a matrix
- [ ] I can decide when a normal loop is clearer
- [ ] I understand that `( ... )` makes a generator, not a tuple
- [ ] I can write a generator function with `yield` and use `next()` and `for`
- [ ] I can explain lazy evaluation and show the memory difference with `sys.getsizeof`
- [ ] I ran `examples.py` and solved `exercises.py` before looking at `solutions.py`

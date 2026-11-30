# Day 23 — Iterators, Generators in Depth, itertools, functools

**Date:** Wednesday 23 Dec 2026 · **Time:** ~2.5–3 hours

## 🎯 Today's goals

By the end of today you will be able to:

- Explain the difference between an **iterable** and an **iterator**
- Use `iter()` and `next()` by hand and understand `StopIteration`
- Build your own **iterator class** with `__iter__` and `__next__`
- Write **generators** with `yield`, and explain how they keep their state
- Build **generator pipelines** that process huge files with tiny memory
- Use `yield from`, infinite generators, and (briefly) `send()`
- Use the most useful tools from **`itertools`**
- Use **`functools`**: `reduce`, `partial`, `lru_cache`, `cache`, `total_ordering`

On Day 13 you saw generator basics. Today we go deep — this is how Python handles big data efficiently.

---

## 1. Iterable vs iterator

These two words sound the same, but they are different:

| | **Iterable** | **Iterator** |
|---|---|---|
| What | Something you **can loop over** | The object that **does the looping** and remembers the position |
| Method | `__iter__()` (returns an iterator) | `__next__()` (returns the next item) **and** `__iter__()` (returns itself) |
| Examples | list, tuple, str, dict, set, range, file | the result of `iter(list)`, generators, file objects, `zip`, `map`, `enumerate` |
| Reusable? | Yes, loop as many times as you want | **No**, once used up, it's empty |

📚 **Analogy:** A **book** is iterable — you can read it many times. A **bookmark** is the iterator — it knows which page you're on. Each reader gets a new bookmark. When the bookmark reaches the end, it's done.

### `iter()` and `next()` by hand

```python
colors = ["red", "green", "blue"]     # iterable
it = iter(colors)                     # get an iterator (a bookmark)

print(next(it))   # red
print(next(it))   # green
print(next(it))   # blue
print(next(it))   # StopIteration  <- error: no more items
```

`next(it, default)` returns `default` instead of raising:

```python
print(next(it, "done"))   # done
```

### What a `for` loop really does

```python
for color in colors:
    print(color)
```

is the same as:

```python
it = iter(colors)
while True:
    try:
        color = next(it)
    except StopIteration:
        break
    print(color)
```

### Iterators are used up

```python
nums = map(lambda x: x * 2, [1, 2, 3])   # map returns an iterator
print(list(nums))    # [2, 4, 6]
print(list(nums))    # []   <- already used up!
```

---

## 2. Building an iterator class

To make your own iterator, write a class with `__iter__` (return `self`) and `__next__` (return the next value or raise `StopIteration`).

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

for n in Countdown(3):
    print(n, end=" ")     # 3 2 1
```

### Iterable class that gives a fresh iterator each time

The `Countdown` above can only be used once. To make a **reusable** iterable, `__iter__` should return a **new** iterator each time — the easiest way is to make `__iter__` a generator (see next section):

```python
class Countdown:
    def __init__(self, start):
        self.start = start
    def __iter__(self):
        n = self.start
        while n > 0:
            yield n
            n -= 1

c = Countdown(3)
print(list(c), list(c))   # [3, 2, 1] [3, 2, 1]   <- works twice
```

---

## 3. Generators in depth

A **generator function** is a function with `yield` instead of (or in addition to) `return`. Calling it does **not** run the code — it returns a **generator object** (an iterator).

```python
def count_up_to(n):
    print("Starting")
    i = 1
    while i <= n:
        yield i            # pause here and give i to the caller
        i += 1
    print("Finished")

gen = count_up_to(3)      # nothing printed yet!
print(next(gen))          # Starting \n 1
print(next(gen))          # 2
print(next(gen))          # 3
print(next(gen, "end"))   # Finished \n end
```

⏸️ **Analogy:** A generator is like a **TV series on pause**. `next()` = "play the next episode". It stops at each `yield` and remembers exactly where it was: all local variables keep their values.

### Why generators? Memory!

```python
import sys
big_list = [x * x for x in range(1_000_000)]   # all values in memory
big_gen  = (x * x for x in range(1_000_000))   # computes one at a time

print(sys.getsizeof(big_list))   # ~8 000 000 bytes
print(sys.getsizeof(big_gen))    # ~200 bytes
```

Generators are **lazy**: they compute a value only when you ask for it. This is perfect for big files, streams, or infinite sequences.

### Generator expressions

Like a list comprehension, but with `( )`:

```python
total = sum(x * x for x in range(10))   # no extra brackets needed inside a call
print(total)   # 285
```

### `return` in a generator

`return` in a generator just **stops it** (raises `StopIteration`). The value you return is not given to a `for` loop.

---

## 4. Generator pipelines — processing large files

The real power: **chain** generators together. Each step pulls one item at a time from the previous step. A 10 GB log file can be processed with almost no memory.

🏭 **Analogy:** A factory assembly line. Each worker does one small job and passes the item to the next worker. Nobody stores the whole production in a warehouse.

```python
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:                 # files are lazy iterators too!
            yield line.rstrip("\n")

def only_errors(lines):
    for line in lines:
        if "ERROR" in line:
            yield line

def extract_message(lines):
    for line in lines:
        yield line.split(" - ", 1)[1]

# Build the pipeline: nothing runs yet
lines = read_lines("app.log")
errors = only_errors(lines)
messages = extract_message(errors)

for msg in messages:                   # NOW it runs, one line at a time
    print(msg)
```

The same pipeline with generator expressions:

```python
with open("app.log", encoding="utf-8") as f:
    lines = (line.rstrip("\n") for line in f)
    errors = (l for l in lines if "ERROR" in l)
    count = sum(1 for _ in errors)
```

---

## 5. `yield from`

`yield from iterable` yields every item from another iterable/generator. It replaces a small loop:

```python
def first_and_second():
    yield from [1, 2]          # same as: for x in [1, 2]: yield x
    yield from "ab"

print(list(first_and_second()))   # [1, 2, 'a', 'b']
```

Very useful for **recursive** generators, for example flattening nested lists:

```python
def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)    # go deeper
        else:
            yield item

print(list(flatten([1, [2, [3, 4]], 5])))   # [1, 2, 3, 4, 5]
```

---

## 6. Infinite generators

A generator can run forever — it's fine, because it only produces a value when asked.

```python
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci()
print([next(fib) for _ in range(10)])   # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

⚠️ Never call `list()` on an infinite generator — your program will freeze. Use `itertools.islice` (below) or `break`.

### `send()` (brief)

You can also **send a value into** a running generator. `yield` then becomes an expression that receives the sent value. This is advanced and rarely needed in everyday code (it was the base of old-style coroutines).

```python
def running_average():
    total, count, average = 0, 0, None
    while True:
        value = yield average      # give average out, receive value in
        total += value
        count += 1
        average = total / count

avg = running_average()
next(avg)              # "prime" the generator: run to the first yield
print(avg.send(10))    # 10.0
print(avg.send(20))    # 15.0
print(avg.send(30))    # 20.0
```

---

## 7. `itertools` — the iterator toolbox

`import itertools` — fast, memory-friendly building blocks. All return **iterators**.

### Infinite iterators

```python
from itertools import count, cycle, repeat, islice

print(list(islice(count(10, 5), 4)))         # [10, 15, 20, 25]
print(list(islice(cycle("AB"), 5)))          # ['A', 'B', 'A', 'B', 'A']
print(list(repeat("hi", 3)))                 # ['hi', 'hi', 'hi']
```

`islice(iterable, stop)` or `islice(iterable, start, stop, step)` — slicing for any iterator (you can't use `[0:5]` on a generator).

### Combining

```python
from itertools import chain, zip_longest

print(list(chain([1, 2], (3, 4), "ab")))     # [1, 2, 3, 4, 'a', 'b']
print(list(zip(["a", "b", "c"], [1, 2])))    # [('a', 1), ('b', 2)]   <- zip stops early
print(list(zip_longest(["a", "b", "c"], [1, 2], fillvalue=0)))
# [('a', 1), ('b', 2), ('c', 0)]
```

### Grouping: `groupby`

`groupby` groups **consecutive** items with the same key. ⚠️ **Sort first** by the same key!

```python
from itertools import groupby

people = [("Ana", "IT"), ("Bo", "HR"), ("Cy", "IT"), ("Di", "HR")]
people.sort(key=lambda p: p[1])                 # sort by department first!
for dept, group in groupby(people, key=lambda p: p[1]):
    print(dept, [name for name, _ in group])
# HR ['Bo', 'Di']
# IT ['Ana', 'Cy']
```

### Combinatorics

```python
from itertools import product, permutations, combinations

print(list(product("AB", [1, 2])))          # [('A', 1), ('A', 2), ('B', 1), ('B', 2)]
print(list(product([0, 1], repeat=2)))      # [(0, 0), (0, 1), (1, 0), (1, 1)]
print(list(permutations("ABC", 2)))         # order matters
# [('A', 'B'), ('A', 'C'), ('B', 'A'), ('B', 'C'), ('C', 'A'), ('C', 'B')]
print(list(combinations("ABC", 2)))         # order does NOT matter
# [('A', 'B'), ('A', 'C'), ('B', 'C')]
```

`product` replaces nested loops; `permutations` = arrangements; `combinations` = choosing a team.

### Running totals: `accumulate`

```python
from itertools import accumulate
import operator

print(list(accumulate([1, 2, 3, 4])))                  # [1, 3, 6, 10]
print(list(accumulate([3, 1, 4, 1, 5], max)))          # [3, 3, 4, 4, 5]  running max
print(list(accumulate([1, 2, 3, 4], operator.mul)))    # [1, 2, 6, 24]
```

Other useful ones: `takewhile`, `dropwhile`, `pairwise` (3.10+), `batched` (3.12+), `starmap`, `tee`, `compress`.

```python
from itertools import pairwise, batched, takewhile
print(list(pairwise([1, 2, 3, 4])))          # [(1, 2), (2, 3), (3, 4)]
print(list(batched(range(7), 3)))            # [(0, 1, 2), (3, 4, 5), (6,)]
print(list(takewhile(lambda x: x < 4, [1, 3, 5, 2])))   # [1, 3]
```

---

## 8. `functools`

### `reduce` — fold a list into one value

```python
from functools import reduce

print(reduce(lambda acc, x: acc + x, [1, 2, 3, 4]))       # 10
print(reduce(lambda acc, x: acc * x, [1, 2, 3, 4], 1))    # 24  (1 = start value)
```

It works like: `((1 + 2) + 3) + 4`. Often `sum()`, `max()` or a loop is clearer — use `reduce` when there is no built-in.

### `partial` — pre-fill some arguments

```python
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)
print(square(5), cube(2))        # 25 8

to_int_from_binary = partial(int, base=2)
print(to_int_from_binary("1010"))   # 10
```

### `lru_cache` and `cache` — memoization for free

```python
from functools import lru_cache, cache

@lru_cache(maxsize=128)     # keeps the 128 most recently used results
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(100))             # 354224848179261915075 (instant)
print(fib.cache_info())     # CacheInfo(hits=98, misses=101, maxsize=128, currsize=101)

@cache                      # same as lru_cache(maxsize=None): unlimited
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)
```

⚠️ Arguments must be **hashable** (no lists/dicts). Only cache **pure** functions (same input → same output, no side effects).

### `total_ordering` — write 2 comparison methods, get all 6

```python
from functools import total_ordering

@total_ordering
class Student:
    def __init__(self, name, grade):
        self.name, self.grade = name, grade
    def __eq__(self, other):
        return self.grade == other.grade
    def __lt__(self, other):
        return self.grade < other.grade

a, b = Student("A", 80), Student("B", 90)
print(a < b, a <= b, a > b, a >= b)   # True True False False
```

---

## ⚠️ Common mistakes

**1. Reusing a used-up iterator/generator**
```python
gen = (x for x in range(3))
print(sum(gen))   # 3
print(sum(gen))   # 0   <- empty now!
# ✅ create a new one, or use a list if you need it many times
```

**2. Calling `list()` on an infinite generator** → program hangs. Use `islice`.

**3. `groupby` without sorting** → the same key appears in several groups.

**4. Forgetting that calling a generator function doesn't run it**
```python
def gen():
    print("hi")
    yield 1
gen()          # ❌ prints nothing — it only created a generator
next(gen())    # ✅ prints "hi"
```

**5. Indexing a generator** — `gen[0]` → `TypeError: 'generator' object is not subscriptable`. Use `next(gen)` or `islice`.

**6. Raising `StopIteration` inside a generator** — since Python 3.7 this becomes `RuntimeError`. Just use `return`.

**7. `lru_cache` with unhashable arguments** — `fib([1, 2])` → `TypeError: unhashable type: 'list'`. Convert to a tuple.

**8. Returning the same iterator from `__iter__` when you want a reusable object** — the second loop gets nothing.

**9. Stopping a file-reading generator early and leaving the file open**
```python
pipeline = extract_message(only_errors(read_lines("app.log")))
first = next(pipeline)     # read_lines is paused INSIDE its 'with' block -> file still open
# ✅ when you stop early, close the generator; this runs the 'with' cleanup
pipeline.close()
```
On Windows an open file can't be deleted or moved, so this bug shows up quickly there.

---

## 📋 Cheat sheet

```python
it = iter(iterable); next(it); next(it, default)

class MyIter:
    def __iter__(self): return self
    def __next__(self): ...; raise StopIteration

def gen():
    yield 1
    yield from other_iterable
    return               # stops the generator

(x * 2 for x in data)    # generator expression

from itertools import (count, cycle, repeat, islice, chain, zip_longest,
                       groupby, product, permutations, combinations,
                       accumulate, pairwise, batched, takewhile)

from functools import reduce, partial, lru_cache, cache, total_ordering
reduce(func, iterable, start)
partial(func, arg, kw=value)
@lru_cache(maxsize=128)  /  @cache   ->  .cache_info(), .cache_clear()
@total_ordering  (+ __eq__ and one of __lt__/__le__/__gt__/__ge__)
```

| Tool | Example | Result |
|---|---|---|
| `count(1)` | 1, 2, 3, ... | infinite |
| `cycle("AB")` | A, B, A, B, ... | infinite |
| `islice(it, 3)` | first 3 items | slicing for iterators |
| `chain(a, b)` | a then b | join iterables |
| `groupby(sorted_data, key)` | groups | sort first! |
| `product(a, b)` | all pairs | nested loops |
| `permutations(x, r)` | ordered | AB ≠ BA |
| `combinations(x, r)` | unordered | AB = BA |
| `accumulate(x)` | running totals | |
| `zip_longest(a, b)` | zip to the longest | `fillvalue=` |

---

## 💼 Interview questions

**Q1. What is the difference between an iterable and an iterator?**
A: An iterable can be looped over; it has `__iter__` which returns an iterator. An iterator has `__next__` (gives the next item, raises `StopIteration` at the end) and `__iter__` returning itself. Iterables like lists can be looped many times; an iterator is used up after one pass.

**Q2. What is a generator, and how is it different from a normal function?**
A: A function containing `yield`. Calling it returns a generator object without running the body. Each `next()` runs until the next `yield`, then pauses and keeps all local state. A normal function runs once to the end and returns one value.

**Q3. Why are generators memory-efficient?**
A: They are lazy: they produce one value at a time on demand instead of building the whole collection in memory. A generator over a million items uses a few hundred bytes.

**Q4. What is the difference between `yield` and `return`?**
A: `return` ends the function and sends back one value. `yield` produces a value and pauses, so the function can continue later and produce more values. In a generator, `return` only stops the iteration.

**Q5. What does `yield from` do?**
A: It delegates to another iterable/generator, yielding all of its values — a shorter replacement for `for x in it: yield x`, commonly used in recursive generators.

**Q6. What is `functools.lru_cache`, and when should you not use it?**
A: A decorator that memoizes results of a function by its arguments, with an optional size limit (least-recently-used items are removed). Don't use it for functions with side effects or results that change over time, or with unhashable arguments.

**Q7. Difference between `permutations` and `combinations`?**
A: Permutations count order (`AB` and `BA` are different); combinations don't (`AB` only). For n=3, r=2: 6 permutations, 3 combinations.

**Q8. Why must data be sorted before `itertools.groupby`?**
A: `groupby` only groups *consecutive* items with the same key; it doesn't look at the whole list. Unsorted data gives several groups for the same key.

---

## ✅ Checklist before moving on

- [ ] I can explain iterable vs iterator with the book/bookmark analogy
- [ ] I can use `iter()` and `next()` by hand and know when `StopIteration` happens
- [ ] I wrote an iterator class with `__iter__` and `__next__`
- [ ] I can explain how a generator pauses and resumes
- [ ] I built a generator pipeline that reads a file line by line
- [ ] I can use `yield from` for a recursive generator
- [ ] I used at least 6 `itertools` functions
- [ ] I can use `reduce`, `partial`, `lru_cache` and `total_ordering`

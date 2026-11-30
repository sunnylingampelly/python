# Day 9 — Tuples and Sets

**Date:** Wednesday 9 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Understand **tuples**: ordered, **immutable** sequences.
- Use tuple **packing and unpacking**, and avoid the single-element tuple trap `(5,)`.
- Use tuples as **dictionary keys** and meet **`namedtuple`**.
- Understand **sets**: unordered collections of **unique** items.
- Use set methods: `add`, `remove`, `discard`, `pop`, `clear`.
- Use set math: **union, intersection, difference, symmetric difference**, subset / superset.
- Know what a **frozenset** is.
- Decide when to use a **list vs tuple vs set**.
- Understand why `in` is **much faster** on a set than on a list.

---

## Part A — Tuples

## 1. What is a tuple?

A tuple is like a list that **cannot be changed** after you create it. It is written with **round brackets** `( )`.

Analogy: a list is a **whiteboard** (you can erase and rewrite). A tuple is a **printed receipt** — once printed, it stays the same.

```python
point = (3, 7)
rgb = (255, 128, 0)
person = ("Maria", 29, "Lisbon")
empty = ()

print(point[0])       # Output: 3
print(person[-1])     # Output: Lisbon
print(rgb[0:2])       # Output: (255, 128)
print(len(person))    # Output: 3
```

Indexing, slicing, `len`, `in`, `for` loops, `min`, `max`, `sum` — all work exactly like lists.

### Immutability

```python
point = (3, 7)
point[0] = 10        # TypeError: 'tuple' object does not support item assignment
point.append(5)      # AttributeError: 'tuple' object has no attribute 'append'
```

Tuples have only **two** methods:

```python
t = (1, 2, 2, 3, 2)
print(t.count(2))    # Output: 3
print(t.index(3))    # Output: 3
```

To "change" a tuple, you create a **new** one:

```python
point = (3, 7)
point = (10, point[1])   # a NEW tuple, the label now points to it
print(point)             # Output: (10, 7)

colors = ("red", "green")
colors = colors + ("blue",)
print(colors)            # Output: ('red', 'green', 'blue')
```

### Why do we want something that can't change?

1. **Safety** — data that should never change (the days of the week, GPS coordinates, a database row) can't be changed by mistake.
2. **Can be a dictionary key / set item** — because they are immutable they are *hashable* (see section 4).
3. **Shows intent** — "this is a fixed record", not "a collection that grows".
4. **A little faster and smaller** than lists.

> ⚠️ A tuple is immutable, but if it **contains** a list, that list can still change:
> ```python
> t = (1, [2, 3])
> t[1].append(4)
> print(t)    # Output: (1, [2, 3, 4])
> ```
> The tuple still points to the same list — the list itself changed.

---

## 2. The single-element tuple trap

The **comma** makes a tuple, not the brackets!

```python
a = (5)
b = (5,)
c = 5,
print(type(a))   # Output: <class 'int'>    <- just a number in brackets!
print(type(b))   # Output: <class 'tuple'>
print(type(c))   # Output: <class 'tuple'>
```

Other ways to create tuples:

```python
print(tuple([1, 2, 3]))   # Output: (1, 2, 3)
print(tuple("abc"))       # Output: ('a', 'b', 'c')
```

---

## 3. Packing and unpacking

**Packing:** put several values into one tuple (brackets are optional).

```python
packed = 1, 2, 3
print(packed)        # Output: (1, 2, 3)
```

**Unpacking:** take values out into separate variables.

```python
name, age, city = ("Maria", 29, "Lisbon")
print(name)          # Output: Maria
print(city)          # Output: Lisbon
```

Starred unpacking works too (like Day 8):

```python
first, *others = (10, 20, 30, 40)
print(first, others) # Output: 10 [20, 30, 40]   <- note: others is a LIST
```

### The famous swap

```python
a = 1
b = 2
a, b = b, a          # right side packs (2, 1), left side unpacks
print(a, b)          # Output: 2 1
```

### Ignore values with `_`

```python
name, _, city = ("Maria", 29, "Lisbon")   # we don't need the age
```

### Unpacking in loops

You already did this with `enumerate` and `zip` — they produce tuples!

```python
students = [("Ana", 91), ("Ben", 78), ("Cy", 85)]
for name, score in students:
    print(f"{name}: {score}")
# Ana: 91
# Ben: 78
# Cy: 85

print(list(enumerate(["a", "b"])))   # Output: [(0, 'a'), (1, 'b')]
```

### Built-ins that return tuples

```python
print(divmod(17, 5))     # Output: (3, 2)   (quotient, remainder)
hours, minutes = divmod(135, 60)
print(f"{hours}h {minutes}m")   # Output: 2h 15m
```

(On Day 11 you'll see that a function returning "multiple values" actually returns a tuple.)

---

## 4. Tuples as dictionary keys (preview)

Dictionaries (tomorrow!) store `key: value` pairs. A key must be **hashable** — basically, immutable. Tuples are hashable (if everything inside them is), lists are not.

```python
city_at = {
    (40.71, -74.00): "New York",
    (51.50, -0.12): "London",
}
print(city_at[(51.50, -0.12)])   # Output: London

# bad = {[1, 2]: "x"}            # TypeError: unhashable type: 'list'
```

Real world: a chess board `{("e", 4): "pawn"}`, a grid of map tiles `{(x, y): "tree"}`.

```python
print(hash((1, 2)))   # works - some big number
# hash([1, 2])        # TypeError: unhashable type: 'list'
```

---

## 5. `namedtuple` — tuples with names

With a normal tuple you must remember that index 0 is the name, 1 is the age... Easy to make mistakes. `namedtuple` lets you use **names** instead of numbers.

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 7)
print(p)          # Output: Point(x=3, y=7)
print(p.x, p.y)   # Output: 3 7
print(p[0])       # Output: 3   (still works like a tuple)

Employee = namedtuple("Employee", "name role salary")   # a string with spaces also works
e = Employee("Lena", "Developer", 52000)
print(f"{e.name} works as {e.role}")   # Output: Lena works as Developer

# e.salary = 60000   # AttributeError - still immutable!
e2 = e._replace(salary=60000)   # creates a NEW one
print(e2)         # Output: Employee(name='Lena', role='Developer', salary=60000)
```

> On Day 20 you'll learn `dataclasses`, the modern "big brother" of namedtuple.

---

## Part B — Sets

## 6. What is a set?

A set is a collection of **unique** items with **no order**. Written with **curly braces** `{ }`.

Analogy: a **bag of stamps** in your collection. You don't keep two of the same stamp, and there is no "first" or "second" stamp — only "do I have it or not?".

```python
fruits = {"apple", "banana", "apple", "cherry"}
print(fruits)        # Output: {'banana', 'cherry', 'apple'}   (order may differ!)
print(len(fruits))   # Output: 3   (the duplicate "apple" is gone)
```

Key facts:
- **No duplicates** — automatically removed.
- **No order** → **no indexing**: `fruits[0]` → `TypeError`.
- Items must be **hashable** (numbers, strings, tuples — not lists).
- The set itself is **mutable** (you can add and remove).

### Creating sets

```python
nums = {1, 2, 3}
from_list = set([1, 2, 2, 3, 3, 3])
print(from_list)          # Output: {1, 2, 3}
letters = set("hello")
print(sorted(letters))    # Output: ['e', 'h', 'l', 'o']

empty_set = set()         # ✅ the ONLY way to make an empty set
not_a_set = {}            # ❌ this is an empty DICTIONARY!
print(type(not_a_set))    # Output: <class 'dict'>
```

### The #1 use: remove duplicates

```python
emails = ["a@x.com", "b@x.com", "a@x.com", "c@x.com", "b@x.com"]
unique = set(emails)
print(len(unique))        # Output: 3
print(sorted(unique))     # Output: ['a@x.com', 'b@x.com', 'c@x.com']
```

If you need to **keep the original order**, use `list(dict.fromkeys(emails))` (you'll understand why tomorrow).

---

## 7. Adding and removing

```python
tags = {"python", "sql"}
tags.add("excel")
tags.add("python")          # already there -> nothing happens
print(sorted(tags))         # Output: ['excel', 'python', 'sql']

tags.update(["git", "docker"])   # add many
print(len(tags))            # Output: 5

tags.remove("sql")          # error if missing (KeyError)
tags.discard("java")        # NO error if missing
item = tags.pop()           # removes and returns an ARBITRARY item
tags.clear()                # empty set
print(tags)                 # Output: set()
```

| Method | If item is missing |
|---|---|
| `remove(x)` | ❌ `KeyError` |
| `discard(x)` | ✅ does nothing |

Use `remove` when the item **must** be there (a missing item is a bug). Use `discard` when "maybe".

---

## 8. Set math (the fun part)

Think of two circles in a **Venn diagram**.

```python
python_devs = {"Ana", "Ben", "Cy", "Dee"}
sql_devs    = {"Cy", "Dee", "Eve"}
```

| Operation | Operator | Method | Meaning | Result |
|---|---|---|---|---|
| Union | `a \| b` | `a.union(b)` | in A **or** B | `{Ana, Ben, Cy, Dee, Eve}` |
| Intersection | `a & b` | `a.intersection(b)` | in A **and** B | `{Cy, Dee}` |
| Difference | `a - b` | `a.difference(b)` | in A but **not** B | `{Ana, Ben}` |
| Symmetric difference | `a ^ b` | `a.symmetric_difference(b)` | in **exactly one** | `{Ana, Ben, Eve}` |

```python
print(sorted(python_devs | sql_devs))   # Output: ['Ana', 'Ben', 'Cy', 'Dee', 'Eve']
print(sorted(python_devs & sql_devs))   # Output: ['Cy', 'Dee']
print(sorted(python_devs - sql_devs))   # Output: ['Ana', 'Ben']
print(sorted(sql_devs - python_devs))   # Output: ['Eve']
print(sorted(python_devs ^ sql_devs))   # Output: ['Ana', 'Ben', 'Eve']
```

> 💡 The **methods** accept any iterable (`a.union([1, 2])` works). The **operators** need sets on both sides.

Real-world examples:
- **Intersection:** "Which friends do we have in common?"
- **Difference:** "Which students did **not** submit homework?" → `all_students - submitted`
- **Union:** "All unique visitors from Monday and Tuesday."
- **Symmetric difference:** "Which settings changed between two config files?"

### Subset and superset

```python
required = {"python", "sql"}
skills = {"python", "sql", "excel"}

print(required <= skills)          # Output: True   (subset)
print(required.issubset(skills))   # Output: True
print(skills >= required)          # Output: True   (superset)
print(required < skills)           # Output: True   (proper subset: subset AND not equal)
print({"a"}.isdisjoint({"b"}))     # Output: True   (no common items)
```

Real world: "Does this candidate have **all** the required skills?" → `required <= skills`.

### Update in place

```python
a = {1, 2, 3}
a |= {4}        # same as a.update({4})
a &= {1, 2, 4}  # keep only common items
print(a)        # Output: {1, 2, 4}
```

---

## 9. frozenset — an immutable set

A `frozenset` is to a set what a tuple is to a list: it cannot change. Because it is immutable, it is hashable — it can be a **dict key** or an item **inside another set**.

```python
fs = frozenset([1, 2, 3])
print(fs)                 # Output: frozenset({1, 2, 3})
# fs.add(4)               # AttributeError
print(fs | {4})           # Output: frozenset({1, 2, 3, 4})  (new object)

# A set of sets is not allowed, but a set of frozensets is:
teams = {frozenset({"Ana", "Ben"}), frozenset({"Cy", "Dee"})}
print(frozenset({"Ben", "Ana"}) in teams)   # Output: True  (order doesn't matter)
```

---

## 10. Performance: why `in` is fast on a set

- **List:** `x in my_list` checks items **one by one** — up to `n` checks. This is **O(n)**.
- **Set:** `x in my_set` uses a **hash** to jump directly to the right place. This is **O(1)** on average — the same speed for 10 items or 10 million.

Analogy: finding a word in a **pile of unsorted papers** (list) vs looking up a word in a **dictionary with tabs** for each letter (set).

```python
import time

big_list = list(range(1_000_000))
big_set = set(big_list)

start = time.perf_counter()
for _ in range(20):
    999_999 in big_list
list_time = time.perf_counter() - start

start = time.perf_counter()
for _ in range(20):
    999_999 in big_set
set_time = time.perf_counter() - start

print(f"list: {list_time:.4f}s  set: {set_time:.6f}s")
# Output (example): list: 0.3000s  set: 0.000004s  -> thousands of times faster!
```

Rule: **if you check `in` many times on a big collection, convert it to a set first.**

---

## 11. List vs tuple vs set — which one?

| | List `[ ]` | Tuple `( )` | Set `{ }` |
|---|---|---|---|
| Ordered | ✅ | ✅ | ❌ |
| Indexing `x[0]` | ✅ | ✅ | ❌ |
| Duplicates | ✅ | ✅ | ❌ (unique) |
| Mutable | ✅ | ❌ | ✅ (`frozenset` ❌) |
| Hashable (dict key) | ❌ | ✅ | ❌ (`frozenset` ✅) |
| `in` speed | slow O(n) | slow O(n) | fast O(1) |
| Typical use | a collection that grows / changes | a fixed record | unique items, fast lookup, set math |

Decision guide:
- "A **to-do list**, a **cart**, rows that I add to" → **list**
- "A **coordinate**, an **RGB color**, a **date (y, m, d)**, a database row" → **tuple**
- "**Unique** visitors, **tags**, banned words, 'have I seen this before?'" → **set**

---

## ⚠️ Common mistakes

**1. Forgetting the comma in a one-item tuple**

```python
# ❌ t = ("apple")     -> str
# ✅ t = ("apple",)    -> tuple
```

**2. `{}` is not an empty set**

```python
# ❌ s = {}        -> dict
# ✅ s = set()
```

**3. Indexing a set**

```python
s = {10, 20, 30}
# ❌ s[0]                -> TypeError: 'set' object is not subscriptable
# ✅ sorted(s)[0]        -> 10   (or list(s), but the order is not guaranteed)
```

**4. Expecting sets to keep order**

```python
# ❌ print(set(["b", "a", "c"]))   order is not guaranteed
# ✅ print(sorted(set(["b", "a", "c"])))   -> ['a', 'b', 'c']
```

**5. Putting a list in a set**

```python
# ❌ {[1, 2], [3, 4]}     -> TypeError: unhashable type: 'list'
# ✅ {(1, 2), (3, 4)}     -> tuples are fine
```

**6. `set("hello")` when you wanted one string**

```python
print(set("hello"))     # {'h', 'e', 'l', 'o'}   <- letters!
print({"hello"})        # {'hello'}              <- one string
```

**7. Using `remove` on something that may not exist** → use `discard`.

---

## 📋 Cheat sheet

| Task | Tuple | Set |
|---|---|---|
| Create | `(1, 2)`, `1, 2`, `tuple(lst)` | `{1, 2}`, `set(lst)` |
| Empty | `()` | `set()` |
| One item | `(5,)` | `{5}` |
| Access | `t[0]`, `t[1:3]` | ❌ — use `in` or loop |
| Add | ❌ (make a new one) | `s.add(x)`, `s.update(iter)` |
| Remove | ❌ | `s.remove(x)`, `s.discard(x)`, `s.pop()` |
| Count / find | `t.count(x)`, `t.index(x)` | — |
| Membership | `x in t` (O(n)) | `x in s` (O(1)) |
| Unpack | `a, b = t`, `a, *rest = t` | — |
| Swap | `a, b = b, a` | — |

| Set math | Operator | Method |
|---|---|---|
| Union | `a \| b` | `a.union(b)` |
| Intersection | `a & b` | `a.intersection(b)` |
| Difference | `a - b` | `a.difference(b)` |
| Symmetric diff. | `a ^ b` | `a.symmetric_difference(b)` |
| Subset | `a <= b` | `a.issubset(b)` |
| Superset | `a >= b` | `a.issuperset(b)` |
| No overlap | — | `a.isdisjoint(b)` |

```python
from collections import namedtuple
Point = namedtuple("Point", "x y")
p = Point(1, 2); p.x; p._replace(x=5)
frozenset([1, 2])     # immutable, hashable set
```

---

## 💼 Interview questions

**Q1. What's the difference between a list and a tuple?**
A: Both are ordered sequences. A list is mutable (you can add/remove/change items); a tuple is immutable. Because of that, tuples are hashable (can be dict keys / set items), slightly faster and smaller, and they communicate "fixed data".

**Q2. How do you create a tuple with one element? Why?**
A: `(5,)` or `5,`. The comma creates the tuple; `(5)` is just the number 5 inside grouping brackets.

**Q3. How do you remove duplicates from a list? What if you need to keep the order?**
A: `list(set(items))` removes duplicates but loses order. To keep order: `list(dict.fromkeys(items))`, because dicts remember insertion order.

**Q4. Why is checking membership faster in a set than in a list?**
A: Sets are built on a **hash table**. Python computes the hash of the item and jumps directly to where it would be — O(1) on average. A list must compare items one by one — O(n).

**Q5. What is the difference between `remove()` and `discard()` on a set?**
A: Both delete an item. `remove()` raises `KeyError` if the item doesn't exist; `discard()` does nothing.

**Q6. What is a frozenset and when would you use it?**
A: An immutable set. Because it is hashable, you can use it as a dictionary key or put it inside another set, e.g. to store unordered pairs/groups like `{frozenset({"Ana", "Ben"})}`.

---

## ✅ Checklist before moving on

- [ ] I can explain "immutable" and show what happens when I try to change a tuple.
- [ ] I know why `(5)` is not a tuple and `(5,)` is.
- [ ] I can pack, unpack and swap with tuples, and use `_` to ignore a value.
- [ ] I can create and use a `namedtuple`.
- [ ] I know why a tuple can be a dict key but a list cannot.
- [ ] I can remove duplicates with `set()` and I know `set()` vs `{}`.
- [ ] I know `remove` vs `discard`.
- [ ] I can use `| & - ^` and subset checks to answer real questions.
- [ ] I can explain what a `frozenset` is.
- [ ] I can choose between list, tuple and set for a given problem.
- [ ] I can explain why `in` is O(1) for sets and O(n) for lists.
- [ ] I finished the exercises and compared with the solutions.

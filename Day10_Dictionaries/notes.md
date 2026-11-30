# Day 10 — Dictionaries

**Date:** Thursday 10 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Understand what a **dictionary** is: a collection of **key → value** pairs.
- Create dictionaries and **read** values safely with `[]` and `.get()`.
- **Add, update and delete** items.
- Loop over `keys()`, `values()` and `items()`.
- Work with **nested dictionaries** and **dicts of lists** (JSON-like data).
- Use dict methods: `setdefault`, `update`, `pop`, `popitem`, `fromkeys`, `copy`.
- **Merge** dictionaries with `|` and `|=`.
- Master the **counting pattern** (word counts, frequencies) and the **grouping pattern**.
- Meet two great helpers from `collections`: **`Counter`** and **`defaultdict`**.

---

## 1. What is a dictionary?

A real dictionary book maps a **word** to its **meaning**. You don't read it from page 1 — you jump straight to the word.

A Python dictionary (`dict`) maps a **key** to a **value**:

```python
phone_book = {
    "Ana": "555-1234",
    "Ben": "555-9876",
}
print(phone_book["Ana"])    # Output: 555-1234
```

Why not a list? With a list you'd need to remember *where* Ana is (`index 0`?). With a dict you just ask for `"Ana"`.

Key facts:
- Written with **curly braces** `{key: value, ...}`.
- **Keys are unique.** Assigning to an existing key replaces the value.
- Keys must be **hashable** (immutable): `str`, `int`, `float`, `tuple`, `bool`... **not** lists.
- Values can be **anything**: numbers, lists, other dicts...
- Dicts **remember insertion order** (since Python 3.7).
- Looking up a key is **very fast** (O(1)), just like sets.

> 💡 Real world: a user profile, product details, settings, a translation table, the JSON that a web API sends you — all are dictionaries.

---

## 2. Creating dictionaries

```python
empty = {}
user = {"name": "Lena", "age": 29, "is_admin": False}
also_user = dict(name="Lena", age=29)            # keys become strings
from_pairs = dict([("a", 1), ("b", 2)])          # from a list of tuples
from_zip = dict(zip(["x", "y"], [10, 20]))       # from two lists
defaults = dict.fromkeys(["red", "green"], 0)    # same value for all keys

print(from_zip)     # Output: {'x': 10, 'y': 20}
print(defaults)     # Output: {'red': 0, 'green': 0}
print(len(user))    # Output: 3   (number of key-value pairs)
```

Duplicate keys: the last one wins.

```python
d = {"a": 1, "a": 2}
print(d)            # Output: {'a': 2}
```

---

## 3. Reading values: `[]` vs `.get()`

```python
user = {"name": "Lena", "age": 29}

print(user["name"])           # Output: Lena
print(user["email"])          # KeyError: 'email'   <- crash!
```

`.get()` is the safe way. It returns `None` (or your default) when the key is missing:

```python
print(user.get("email"))               # Output: None
print(user.get("email", "no email"))   # Output: no email
print(user.get("name", "unknown"))     # Output: Lena
```

Check first with `in` (it checks **keys**, not values):

```python
print("age" in user)      # Output: True
print(29 in user)         # Output: False   (29 is a value, not a key)
print(29 in user.values())  # Output: True
```

When to use which?
- `d[key]` → when the key **must** exist (missing key = a real bug, so crashing is good).
- `d.get(key, default)` → when the key is **optional**.

---

## 4. Adding, updating and deleting

```python
stock = {"apple": 10, "banana": 5}

stock["cherry"] = 20         # add a new key
stock["apple"] = 12          # update an existing key
stock["banana"] += 3         # update using the old value
print(stock)                 # Output: {'apple': 12, 'banana': 8, 'cherry': 20}

del stock["cherry"]          # delete (KeyError if missing)
print(stock)                 # Output: {'apple': 12, 'banana': 8}

qty = stock.pop("banana")    # delete AND get the value back
print(qty, stock)            # Output: 8 {'apple': 12}

print(stock.pop("kiwi", 0))  # Output: 0   (default -> no error)

stock.clear()
print(stock)                 # Output: {}
```

### `popitem()` — remove the LAST inserted pair

```python
d = {"a": 1, "b": 2, "c": 3}
print(d.popitem())   # Output: ('c', 3)
print(d)             # Output: {'a': 1, 'b': 2}
```

Useful for "undo the last thing" (LIFO = last in, first out).

---

## 5. Looping over a dictionary

```python
prices = {"coffee": 3.5, "tea": 2.0, "cake": 4.25}
```

**Keys** (the default):

```python
for item in prices:              # same as: for item in prices.keys():
    print(item)
# coffee
# tea
# cake
```

**Values:**

```python
for price in prices.values():
    print(price)
# 3.5 / 2.0 / 4.25
print(sum(prices.values()))      # Output: 9.75
```

**Keys and values together** — the one you will use most:

```python
for item, price in prices.items():
    print(f"{item:<8} ${price:>5.2f}")
# coffee   $ 3.50
# tea      $ 2.00
# cake     $ 4.25
```

`items()` gives tuples `(key, value)`, and we unpack them (Day 9!).

```python
print(list(prices.items()))  # Output: [('coffee', 3.5), ('tea', 2.0), ('cake', 4.25)]
print(list(prices.keys()))   # Output: ['coffee', 'tea', 'cake']
```

### Sorting a dict for display

```python
for item in sorted(prices):                    # by key
    print(item, prices[item])

# by value, highest first (key= is explained on Day 12)
for item, price in sorted(prices.items(), key=lambda pair: pair[1], reverse=True):
    print(item, price)
# cake 4.25 / coffee 3.5 / tea 2.0
```

Shortcut for "the key with the biggest value":

```python
print(max(prices, key=prices.get))   # Output: cake
```

### ⚠️ Don't change the size of a dict while looping over it

```python
for k in prices:
    if prices[k] < 3:
        del prices[k]     # RuntimeError: dictionary changed size during iteration

# ✅ loop over a copy of the keys
for k in list(prices):
    if prices[k] < 3:
        del prices[k]
```

---

## 6. Useful dict methods

### `update()` — add / overwrite many pairs

```python
settings = {"theme": "light", "font": 12}
settings.update({"theme": "dark", "lang": "en"})
print(settings)   # Output: {'theme': 'dark', 'font': 12, 'lang': 'en'}
```

### `setdefault()` — "get it, or create it with this default"

```python
d = {}
d.setdefault("fruits", []).append("apple")
d.setdefault("fruits", []).append("pear")   # key exists -> returns the existing list
print(d)          # Output: {'fruits': ['apple', 'pear']}
```

### `copy()` — shallow copy (same trap as lists!)

```python
original = {"tags": ["a"]}
c = original.copy()
c["tags"].append("b")
print(original)   # Output: {'tags': ['a', 'b']}   <- inner list shared!
# use copy.deepcopy(original) for nested data
```

---

## 7. Merging dictionaries with `|`

Since Python 3.9 you can merge with the `|` operator. If a key is in both, the **right side wins**.

```python
defaults = {"theme": "light", "font": 12, "lang": "en"}
user_prefs = {"theme": "dark"}

config = defaults | user_prefs        # a NEW dict
print(config)     # Output: {'theme': 'dark', 'font': 12, 'lang': 'en'}

defaults |= {"font": 14}              # update in place
print(defaults)   # Output: {'theme': 'light', 'font': 14, 'lang': 'en'}
```

Older way you'll see in other people's code: `{**defaults, **user_prefs}`.

> Real world: "default settings" merged with "user settings" — exactly how many apps load their configuration.

---

## 8. Nested dictionaries (JSON-like data)

Real data is usually nested: dicts inside dicts, lists inside dicts. This is exactly what **JSON** looks like (the format web APIs use — Day 16 and 26).

```python
user = {
    "id": 101,
    "name": "Lena",
    "address": {
        "city": "Berlin",
        "zip": "10115",
    },
    "skills": ["python", "sql"],
    "projects": [
        {"title": "Website", "stars": 12},
        {"title": "Bot", "stars": 40},
    ],
}

print(user["address"]["city"])          # Output: Berlin
print(user["skills"][0])                # Output: python
print(user["projects"][1]["title"])     # Output: Bot

user["address"]["city"] = "Munich"      # change a nested value
user["skills"].append("docker")         # change a nested list
```

Read it **from left to right**: `user` → its `"projects"` (a list) → item `1` (a dict) → its `"title"`.

Safe access when a level might be missing:

```python
phone = user.get("contact", {}).get("phone", "N/A")
print(phone)       # Output: N/A
```

Loop through nested data:

```python
total_stars = 0
for project in user["projects"]:
    total_stars += project["stars"]
print(total_stars)   # Output: 52
```

A **list of dicts** is the most common shape of real data (rows of a table):

```python
employees = [
    {"name": "Ana", "dept": "IT", "salary": 5000},
    {"name": "Ben", "dept": "HR", "salary": 4200},
    {"name": "Cy",  "dept": "IT", "salary": 6100},
]
for e in employees:
    if e["dept"] == "IT":
        print(e["name"])
# Ana
# Cy
```

Pretty-print nested data with the `json` module:

```python
import json
print(json.dumps(user["address"], indent=2))
# {
#   "city": "Munich",
#   "zip": "10115"
# }
```

---

## 9. The counting pattern ⭐

Counting things is one of the most common tasks in programming. Learn this pattern by heart.

```python
text = "the cat and the dog and the bird"
counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)
# Output: {'the': 3, 'cat': 1, 'and': 2, 'dog': 1, 'bird': 1}
```

How `counts.get(word, 0) + 1` works:
- First time we see "the": `get` returns `0` (default) → store `1`.
- Second time: `get` returns `1` → store `2`. And so on.

Same pattern for letters, votes, errors in a log file, products sold...

---

## 10. The grouping pattern — dict of lists

Put items into "buckets" by some property:

```python
words = ["apple", "avocado", "banana", "blueberry", "cherry"]
by_letter = {}
for w in words:
    first = w[0]
    if first not in by_letter:
        by_letter[first] = []
    by_letter[first].append(w)
print(by_letter)
# Output: {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

Shorter with `setdefault`:

```python
by_letter = {}
for w in words:
    by_letter.setdefault(w[0], []).append(w)
```

Real world: group employees by department, orders by customer, files by extension.

---

## 11. `collections.Counter` and `defaultdict`

Python has ready-made tools for the two patterns above.

### `Counter` — counting made easy

```python
from collections import Counter

votes = ["red", "blue", "red", "green", "red", "blue"]
c = Counter(votes)
print(c)                    # Output: Counter({'red': 3, 'blue': 2, 'green': 1})
print(c["red"])             # Output: 3
print(c["purple"])          # Output: 0   (no KeyError!)
print(c.most_common(2))     # Output: [('red', 3), ('blue', 2)]

letters = Counter("mississippi")
print(letters.most_common(1))   # Output: [('i', 4)]
```

A `Counter` is a dict, so `items()`, `keys()`, loops — all work.

### `defaultdict` — a dict with an automatic default value

```python
from collections import defaultdict

by_dept = defaultdict(list)       # missing keys start as an empty list
by_dept["IT"].append("Ana")       # no need to create the list first!
by_dept["IT"].append("Cy")
by_dept["HR"].append("Ben")
print(dict(by_dept))   # Output: {'IT': ['Ana', 'Cy'], 'HR': ['Ben']}

totals = defaultdict(int)         # missing keys start at 0
totals["apple"] += 5
print(totals["apple"], totals["kiwi"])   # Output: 5 0
```

`defaultdict(list)` → `[]`, `defaultdict(int)` → `0`, `defaultdict(set)` → `set()`.

> ⚠️ With a `defaultdict`, just *reading* a missing key **creates** it. Use `in` if you only want to check.

---

## 12. Dict vs list — when to use which

| Question | Use |
|---|---|
| "Give me item number 3" (position matters) | list |
| "Give me the price **of coffee**" (lookup by name/ID) | dict |
| Things in order that you add to | list |
| Labeled fields of one object (name, age, email) | dict |
| Many records | list of dicts |
| Count / group things | dict (`Counter`, `defaultdict`) |

---

## ⚠️ Common mistakes

**1. `KeyError` from a missing key**

```python
# ❌ print(user["email"])
# ✅ print(user.get("email", "N/A"))
```

**2. Using a list as a key**

```python
# ❌ d = {["x", "y"]: 1}     -> TypeError: unhashable type: 'list'
# ✅ d = {("x", "y"): 1}
```

**3. Thinking `in` checks values**

```python
d = {"a": 1}
# ❌ 1 in d            -> False
# ✅ 1 in d.values()   -> True
```

**4. Looping without `.items()`**

```python
# ❌ for k, v in prices:          -> ValueError (keys are strings, can't unpack)
# ✅ for k, v in prices.items():
```

**5. Deleting while looping** → `RuntimeError`. Loop over `list(d)` instead.

**6. Empty dict vs empty set**

```python
# {} is a dict. set() is a set.
```

**7. Shallow copy of nested data** → use `copy.deepcopy()`.

---

## 📋 Cheat sheet

| Task | Code |
|---|---|
| Create | `{}`, `{"a": 1}`, `dict(a=1)`, `dict(zip(keys, values))` |
| Same value for many keys | `dict.fromkeys(keys, 0)` |
| Read (must exist) | `d[key]` |
| Read (safe) | `d.get(key, default)` |
| Key exists? | `key in d` |
| Add / change | `d[key] = value` |
| Change many | `d.update(other)` / `d \|= other` |
| Merge into new | `d1 \| d2` (right wins) |
| Delete | `del d[key]` |
| Delete + return | `d.pop(key, default)` |
| Remove last pair | `d.popitem()` |
| Get or create | `d.setdefault(key, [])` |
| Empty | `d.clear()` |
| Loop keys | `for k in d:` |
| Loop values | `for v in d.values():` |
| Loop both | `for k, v in d.items():` |
| Count items | `d[x] = d.get(x, 0) + 1` / `Counter(items)` |
| Group items | `d.setdefault(k, []).append(x)` / `defaultdict(list)` |
| Key with max value | `max(d, key=d.get)` |
| Pretty print | `json.dumps(d, indent=2)` |

---

## 💼 Interview questions

**Q1. What can be a dictionary key?**
A: Any **hashable** object — usually immutable types: `str`, `int`, `float`, `bool`, `tuple` (if its contents are hashable), `frozenset`. Lists, dicts and sets cannot be keys.

**Q2. What's the difference between `d[key]` and `d.get(key)`?**
A: `d[key]` raises `KeyError` when the key is missing. `d.get(key, default)` returns `default` (or `None`) instead.

**Q3. What is the time complexity of a dictionary lookup?**
A: O(1) on average, because dicts are implemented as hash tables. That's why dicts are great for fast lookups by ID or name.

**Q4. Are dictionaries ordered?**
A: Yes — since Python 3.7 dictionaries keep the **insertion order** (it's part of the language). Sorting still requires `sorted()`.

**Q5. How do you merge two dictionaries?**
A: `merged = d1 | d2` (Python 3.9+), or `{**d1, **d2}`, or `d1.update(d2)` (in place). If a key is in both, the value from `d2` wins.

**Q6. How would you count word frequencies in a text?**
A: Loop over `text.split()` and do `counts[w] = counts.get(w, 0) + 1`, or simply `Counter(text.split())`, and use `.most_common(n)` to get the top words.

---

## ✅ Checklist before moving on

- [ ] I can explain what a key and a value are, with a real-world example.
- [ ] I know which types can be keys and why.
- [ ] I know when to use `d[key]` and when to use `d.get(key, default)`.
- [ ] I can add, update and delete items, and I know `pop` vs `popitem` vs `del`.
- [ ] I can loop with `keys()`, `values()` and `items()`.
- [ ] I can read and change values in nested dicts and lists of dicts.
- [ ] I can merge dicts with `|` and know which side wins.
- [ ] I can write the counting pattern without looking.
- [ ] I can group items with `setdefault` or `defaultdict(list)`.
- [ ] I can use `Counter` and `.most_common()`.
- [ ] I finished the exercises and compared with the solutions.

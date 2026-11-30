# Week 2 Review Quiz (Days 8–13)

Answer all 20 questions on paper or in a file **before** you look at the answers at the bottom.
For code questions, guess the output first, then check it in the Python REPL.

**Score guide:** 18–20 excellent · 15–17 good · below 15 → re-read the notes for the topics you missed.

---

### Questions

**1.** What is printed?
```python
nums = [3, 1, 2]
result = nums.sort()
print(result)
```

**2.** What is the output of `print([1, 2, 3, 4, 5][1:4])`?

**3.** What is the difference between `list.append(x)` and `list.extend(x)` when `x = [4, 5]`?

**4.** What is printed?
```python
a = [1, 2]
b = a
b.append(3)
print(a)
```

**5.** Why can a tuple be used as a dictionary key, but a list cannot?

**6.** What is printed?
```python
s = {1, 2, 3}
t = {3, 4}
print(s & t, s - t)
```

**7.** How do you create an **empty set**? Why not `{}`?

**8.** What is the difference between `d["key"]` and `d.get("key")` when the key does not exist?

**9.** What is printed?
```python
prices = {"apple": 2, "pear": 3}
for k, v in prices.items():
    print(k, v * 2)
```

**10.** What is printed?
```python
def f(a, b=10, *args, **kwargs):
    print(a, b, args, kwargs)

f(1, 2, 3, 4, x=5)
```

**11.** What is wrong with this function?
```python
def add_item(item, items=[]):
    items.append(item)
    return items
```

**12.** What is printed?
```python
x = 5
def change():
    x = 10
change()
print(x)
```

**13.** Rewrite this with `sorted` and a `lambda` so the students are sorted by score, highest first:
```python
students = [("Ana", 82), ("Bob", 95), ("Chen", 78)]
```

**14.** What is printed? `print(list(map(lambda x: x * 2, filter(lambda x: x > 2, [1, 2, 3, 4]))))`

**15.** What is printed?
```python
def countdown(n):
    if n == 0:
        return "Go!"
    return str(n) + " " + countdown(n - 1)

print(countdown(3))
```

**16.** What is a closure? Give a one-line description.

**17.** Rewrite as a list comprehension:
```python
result = []
for w in ["a", "bb", "ccc"]:
    if len(w) > 1:
        result.append(w.upper())
```

**18.** What is the difference between these two?
```python
[x for x in nums if x > 0]
[x if x > 0 else 0 for x in nums]
```

**19.** What is printed?
```python
gen = (x * x for x in range(4))
print(sum(gen))
print(sum(gen))
```

**20.** What does `yield` do, and why can a generator be infinite but a list cannot?

---
---

### Answers

**1.** `None` — `.sort()` changes the list **in place** and returns `None`. Use `sorted(nums)` to get a new list.

**2.** `[2, 3, 4]` — start index 1 included, end index 4 excluded.

**3.** `append([4, 5])` adds **one** item (the whole list): `[1, 2, 3, [4, 5]]`. `extend([4, 5])` adds **each** item: `[1, 2, 3, 4, 5]`.

**4.** `[1, 2, 3]` — `b = a` does not copy; both names point to the **same** list. Use `a.copy()` or `a[:]` to copy.

**5.** Dict keys must be **hashable** (immutable). Tuples can't change, so they are hashable; lists can change, so they are not.

**6.** `{3} {1, 2}` — `&` is intersection, `-` is difference.

**7.** `set()`. `{}` creates an empty **dict**.

**8.** `d["key"]` raises `KeyError`. `d.get("key")` returns `None` (or a default: `d.get("key", 0)`).

**9.**
```
apple 4
pear 6
```

**10.** `1 2 (3, 4) {'x': 5}`

**11.** A **mutable default argument**: the same list is shared between all calls, so items pile up. Fix: `def add_item(item, items=None):` then `if items is None: items = []`.

**12.** `5` — `x = 10` inside the function creates a new **local** variable. The global `x` is unchanged (you'd need `global x`).

**13.** `sorted(students, key=lambda s: s[1], reverse=True)` → `[('Bob', 95), ('Ana', 82), ('Chen', 78)]`

**14.** `[6, 8]` — filter keeps 3 and 4, map doubles them.

**15.** `3 2 1 Go!`

**16.** An inner function that **remembers variables from the outer function** even after the outer function has finished.

**17.** `result = [w.upper() for w in ["a", "bb", "ccc"] if len(w) > 1]` → `['BB', 'CCC']`

**18.** The first is a **filter**: it drops non-positive numbers (result can be shorter). The second **changes** every item: non-positive numbers become `0` (same length).

**19.** `14` then `0` — a generator is used up after one pass.

**20.** `yield` returns a value and **pauses** the function, keeping its state; the next request continues after the `yield`. A generator makes values **one at a time on demand** (lazy), so it never needs memory for all values. A list stores all its values at once, so an infinite list would need infinite memory.

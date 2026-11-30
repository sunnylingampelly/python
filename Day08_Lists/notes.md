# Day 8 — Lists

**Date:** Tuesday 8 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Understand what a **list** is and why we need it.
- Create lists, read items with **indexing** and **slicing**.
- Understand **mutability**: lists can change after you create them.
- Use the main list methods: `append`, `insert`, `extend`, `remove`, `pop`, `clear`, `index`, `count`, `sort`, `reverse`.
- Know the difference between `sorted()` and `.sort()`.
- Avoid the two famous traps: **aliasing** and the **shallow copy** trap.
- Work with **nested lists** (2D grids / matrices).
- Use common **looping patterns** and **unpacking** (including `*rest`).
- Use `in`, `len`, `min`, `max`, `sum` with lists.

---

## 1. What is a list?

Imagine a **shopping list** on paper. It has items in a fixed **order**, you can **add** items, **cross out** items, and **change** items. A Python list is exactly that.

Without lists, storing 5 scores looks like this:

```python
score1 = 72
score2 = 88
score3 = 95
score4 = 60
score5 = 79
```

With a list:

```python
scores = [72, 88, 95, 60, 79]
print(scores)        # Output: [72, 88, 95, 60, 79]
print(len(scores))   # Output: 5
```

A list:
- is written with **square brackets** `[ ]`, items separated by commas
- keeps items **in order**
- can contain **duplicates**
- can contain **any type**, even mixed types
- is **mutable** (you can change it)

### Creating lists

```python
empty = []                         # an empty list
fruits = ["apple", "banana", "cherry"]
mixed = [1, "two", 3.0, True, None]  # allowed, but usually we keep one type
numbers = list(range(1, 6))        # [1, 2, 3, 4, 5]
letters = list("hello")            # ['h', 'e', 'l', 'l', 'o']
words = "red green blue".split()   # ['red', 'green', 'blue']
zeros = [0] * 5                    # [0, 0, 0, 0, 0]
```

> 💡 Real world: a list of products in a cart, the messages in a chat, the rows from a CSV file, the daily temperatures this month.

---

## 2. Indexing — getting one item

Each item has a position number called an **index**. Indexes start at **0**.

```
 fruits =  ["apple", "banana", "cherry", "mango"]
 index:       0         1         2        3
 negative:   -4        -3        -2       -1
```

```python
fruits = ["apple", "banana", "cherry", "mango"]
print(fruits[0])    # Output: apple
print(fruits[2])    # Output: cherry
print(fruits[-1])   # Output: mango   (last item)
print(fruits[-2])   # Output: cherry  (second from the end)
```

If the index does not exist, you get an error:

```python
print(fruits[10])   # IndexError: list index out of range
```

The last valid index is always `len(fruits) - 1`.

---

## 3. Slicing — getting a part of the list

Slicing works exactly like with strings (Day 4): `list[start:stop:step]`. The `stop` index is **not included**.

```python
nums = [10, 20, 30, 40, 50, 60]
print(nums[1:4])    # Output: [20, 30, 40]
print(nums[:3])     # Output: [10, 20, 30]      (first 3)
print(nums[3:])     # Output: [40, 50, 60]      (from index 3 to the end)
print(nums[-2:])    # Output: [50, 60]          (last 2)
print(nums[::2])    # Output: [10, 30, 50]      (every 2nd item)
print(nums[::-1])   # Output: [60, 50, 40, 30, 20, 10]  (reversed copy)
print(nums[:])      # Output: [10, 20, 30, 40, 50, 60]  (a full copy)
```

A slice **never** gives an IndexError — it just returns fewer items:

```python
print(nums[4:100])  # Output: [50, 60]
print(nums[10:20])  # Output: []
```

---

## 4. Mutability — lists can change

Strings are **immutable** (you cannot change a character). Lists are **mutable**: you can change, add and remove items **in place**.

```python
word = "cat"
# word[0] = "b"     # TypeError: 'str' object does not support item assignment

pets = ["cat", "dog", "fish"]
pets[0] = "bird"
print(pets)          # Output: ['bird', 'dog', 'fish']
```

You can even replace a whole slice:

```python
nums = [1, 2, 3, 4, 5]
nums[1:3] = [20, 30]
print(nums)          # Output: [1, 20, 30, 4, 5]
nums[1:3] = []       # delete items 1 and 2
print(nums)          # Output: [1, 4, 5]
```

And delete with `del`:

```python
nums = [1, 2, 3, 4, 5]
del nums[0]
print(nums)          # Output: [2, 3, 4, 5]
del nums[-2:]
print(nums)          # Output: [2, 3]
```

---

## 5. List methods

A **method** is a function that belongs to an object. You call it with a dot: `my_list.append(x)`.

### Adding items

```python
cart = ["milk"]
cart.append("bread")            # add ONE item at the end
print(cart)                     # Output: ['milk', 'bread']

cart.insert(0, "eggs")          # insert at a position
print(cart)                     # Output: ['eggs', 'milk', 'bread']

cart.extend(["rice", "tea"])    # add MANY items (from another list)
print(cart)                     # Output: ['eggs', 'milk', 'bread', 'rice', 'tea']
```

⚠️ `append` vs `extend`:

```python
a = [1, 2]
a.append([3, 4])
print(a)       # Output: [1, 2, [3, 4]]   <- one item: a list inside a list!

b = [1, 2]
b.extend([3, 4])
print(b)       # Output: [1, 2, 3, 4]
```

You can also join lists with `+` (this creates a **new** list):

```python
print([1, 2] + [3, 4])    # Output: [1, 2, 3, 4]
```

### Removing items

```python
cart = ["eggs", "milk", "bread", "milk"]

cart.remove("milk")   # removes the FIRST matching VALUE
print(cart)           # Output: ['eggs', 'bread', 'milk']

last = cart.pop()     # removes and RETURNS the last item
print(last, cart)     # Output: milk ['eggs', 'bread']

first = cart.pop(0)   # removes and returns the item at index 0
print(first, cart)    # Output: eggs ['bread']

cart.clear()          # removes everything
print(cart)           # Output: []
```

- `remove(value)` → by **value**. Error if the value is not in the list (`ValueError`).
- `pop(index)` → by **position**. Gives the item back to you. Error on an empty list (`IndexError`).
- `del lst[i]` → by position, gives nothing back.

### Finding and counting

```python
letters = ["a", "b", "c", "b", "b"]
print(letters.index("b"))   # Output: 1   (first position of "b")
print(letters.count("b"))   # Output: 3
print("z" in letters)       # Output: False
# letters.index("z")        # ValueError: 'z' is not in list
```

Safe pattern: check with `in` before calling `index` or `remove`.

```python
if "z" in letters:
    letters.remove("z")
```

### Sorting and reversing

```python
nums = [5, 2, 9, 1]
nums.sort()                 # sorts IN PLACE, returns None
print(nums)                 # Output: [1, 2, 5, 9]

nums.sort(reverse=True)
print(nums)                 # Output: [9, 5, 2, 1]

nums.reverse()              # reverses the current order (no sorting!)
print(nums)                 # Output: [1, 2, 5, 9]

names = ["bob", "alice", "Carol"]
names.sort()
print(names)                # Output: ['Carol', 'alice', 'bob']  (capital letters come first!)
names.sort(key=str.lower)   # sort ignoring case
print(names)                # Output: ['alice', 'bob', 'Carol']

words = ["kiwi", "banana", "fig"]
words.sort(key=len)         # sort by length
print(words)                # Output: ['fig', 'kiwi', 'banana']
```

> `key=` tells Python **what to compare**. We'll go much deeper into `key` on Day 12 with `lambda`.

---

## 6. `sorted()` vs `.sort()`

This is a very common interview question.

| | `my_list.sort()` | `sorted(my_list)` |
|---|---|---|
| Changes the original? | ✅ Yes (in place) | ❌ No |
| Returns | `None` | a **new** list |
| Works on | lists only | **any** iterable (string, tuple, set, dict...) |

```python
original = [3, 1, 2]
new = sorted(original)
print(original)    # Output: [3, 1, 2]   (unchanged)
print(new)         # Output: [1, 2, 3]

print(sorted("python"))   # Output: ['h', 'n', 'o', 'p', 't', 'y']

result = original.sort()
print(result)      # Output: None   <- classic bug!
print(original)    # Output: [1, 2, 3]
```

Same idea for reversing: `my_list.reverse()` changes the list; `reversed(my_list)` gives an iterator you can loop over or turn into a list with `list(reversed(my_list))`.

---

## 7. Aliasing and copying ⚠️ (very important)

### Aliasing: two names, one list

A variable is a **label**, not a box. When you write `b = a`, you don't copy the list — you put a **second label on the same list**.

```python
a = [1, 2, 3]
b = a           # b is another name for the SAME list
b.append(4)
print(a)        # Output: [1, 2, 3, 4]   <- a changed too!
print(a is b)   # Output: True  (same object)
```

Analogy: you and your friend share **one** Google Doc. If your friend edits it, you see the changes. That's aliasing.

### Making a real copy

```python
a = [1, 2, 3]
b = a.copy()    # or a[:]  or list(a)
b.append(4)
print(a)        # Output: [1, 2, 3]
print(b)        # Output: [1, 2, 3, 4]
print(a == b, a is b)   # Output: False False
```

- `==` checks if the **values** are equal.
- `is` checks if they are the **same object** in memory.

### The shallow copy trap

`.copy()` is a **shallow** copy: it copies the outer list, but **inner lists are still shared**.

```python
grid = [[1, 2], [3, 4]]
copy_grid = grid.copy()
copy_grid[0].append(99)
print(grid)        # Output: [[1, 2, 99], [3, 4]]   <- original changed!
```

Analogy: you photocopied a folder's **index page**, but both index pages still point to the **same documents** inside.

Fix: a **deep copy** copies everything, all levels down.

```python
import copy
grid = [[1, 2], [3, 4]]
deep = copy.deepcopy(grid)
deep[0].append(99)
print(grid)        # Output: [[1, 2], [3, 4]]
print(deep)        # Output: [[1, 2, 99], [3, 4]]
```

### The `[[0] * 3] * 3` trap

```python
# ❌ Wrong: the SAME inner list 3 times
board = [[0] * 3] * 3
board[0][0] = 1
print(board)       # Output: [[1, 0, 0], [1, 0, 0], [1, 0, 0]]

# ✅ Right: 3 different inner lists
board = []
for _ in range(3):
    board.append([0] * 3)
board[0][0] = 1
print(board)       # Output: [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

(On Day 13 you'll write this in one line: `[[0] * 3 for _ in range(3)]`.)

---

## 8. Nested lists — 2D grids and matrices

A list can contain other lists. This is perfect for tables, game boards, spreadsheets and matrices.

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print(matrix[0])      # Output: [1, 2, 3]   (first row)
print(matrix[1][2])   # Output: 6           (row 1, column 2)
print(len(matrix))    # Output: 3           (number of rows)
print(len(matrix[0])) # Output: 3           (number of columns)
```

Think `matrix[row][column]` — like "floor, then room number" in a building.

Looping over a 2D list:

```python
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()
# Output:
# 1 2 3
# 4 5 6
# 7 8 9
```

Sum of each row, and a column:

```python
for row in matrix:
    print(sum(row), end=" ")      # Output: 6 15 24
print()

col_1 = []
for row in matrix:
    col_1.append(row[1])
print(col_1)                      # Output: [2, 5, 8]
```

Real-world example — a seat map for a cinema:

```python
seats = [
    ["O", "O", "X"],
    ["X", "O", "O"],
]
seats[0][1] = "X"        # book row 0, seat 1
for row in seats:
    print(" ".join(row))
# Output:
# O X X
# X O O
```

---

## 9. Looping patterns

### Pattern 1: loop over items (most common)

```python
for fruit in ["apple", "banana"]:
    print(fruit.upper())
# APPLE
# BANANA
```

### Pattern 2: need the index too → `enumerate`

```python
tasks = ["wash car", "buy milk"]
for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")
# 1. wash car
# 2. buy milk
```

### Pattern 3: two lists together → `zip`

```python
names = ["Ana", "Ben"]
ages = [31, 25]
for name, age in zip(names, ages):
    print(f"{name} is {age}")
# Ana is 31
# Ben is 25
```

### Pattern 4: build a new list (accumulator)

```python
prices = [10, 25, 40]
with_tax = []
for p in prices:
    with_tax.append(p * 1.2)
print(with_tax)          # Output: [12.0, 30.0, 48.0]
```

### Pattern 5: filter

```python
numbers = [5, 12, 7, 20, 3]
big = []
for n in numbers:
    if n > 6:
        big.append(n)
print(big)               # Output: [12, 7, 20]
```

### Pattern 6: find the first match

```python
emails = ["a@x.com", "admin@site.com", "b@x.com"]
found = None
for e in emails:
    if e.startswith("admin"):
        found = e
        break
print(found)             # Output: admin@site.com
```

### ⚠️ Don't remove items from a list while looping over it

```python
nums = [1, 2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
print(nums)    # Output: [1, 2, 3]   <- one 2 was skipped!
```

Loop over a **copy** (`for n in nums[:]:`) or build a **new** list instead.

---

## 10. Unpacking

You can take the items out of a list into separate variables in one line:

```python
point = [3, 7]
x, y = point
print(x, y)          # Output: 3 7
```

The number of variables must match the number of items:

```python
a, b = [1, 2, 3]     # ValueError: too many values to unpack
```

### Starred unpacking `*`

A `*name` collects "all the rest" into a list:

```python
first, *rest = [1, 2, 3, 4]
print(first, rest)          # Output: 1 [2, 3, 4]

*start, last = [1, 2, 3, 4]
print(start, last)          # Output: [1, 2, 3] 4

head, *middle, tail = ["start", "a", "b", "c", "end"]
print(middle)               # Output: ['a', 'b', 'c']
```

Real world: a line from a CSV file:

```python
line = "Maria,29,Lisbon,Developer"
name, age, *other = line.split(",")
print(name, age, other)     # Output: Maria 29 ['Lisbon', 'Developer']
```

`*` also "spreads" a list:

```python
nums = [1, 2, 3]
print(*nums)                # Output: 1 2 3     (same as print(1, 2, 3))
combined = [0, *nums, 4]
print(combined)             # Output: [0, 1, 2, 3, 4]
```

Swap two items (no temporary variable):

```python
colors = ["red", "blue"]
colors[0], colors[1] = colors[1], colors[0]
print(colors)               # Output: ['blue', 'red']
```

---

## 11. Built-in functions with lists

```python
temps = [21.5, 19.0, 25.3, 23.1]
print(len(temps))            # Output: 4
print(min(temps))            # Output: 19.0
print(max(temps))            # Output: 25.3
print(sum(temps))            # Output: 88.9
print(round(sum(temps) / len(temps), 2))   # Output: 22.23  (average)
print(25.3 in temps)         # Output: True
print(30 not in temps)       # Output: True
```

- `min()` / `max()` on an **empty** list → `ValueError`. Check `if temps:` first. (An empty list is **falsy**.)
- `sum()` only works with numbers.
- `min` / `max` also work on strings (alphabetical order): `max(["pear", "apple"])` → `'pear'`.

Comparing lists works item by item:

```python
print([1, 2, 3] == [1, 2, 3])   # Output: True
print([1, 2] < [1, 3])          # Output: True
```

Joining a list of strings into one string:

```python
words = ["Python", "is", "fun"]
print(" ".join(words))          # Output: Python is fun
print("-".join(["2026", "12", "08"]))   # Output: 2026-12-08
```

---

## ⚠️ Common mistakes

**1. `x = x.sort()`**

```python
# ❌ Wrong
nums = [3, 1, 2]
nums = nums.sort()
print(nums)        # Output: None

# ✅ Right
nums.sort()        # or: nums = sorted(nums)
```

**2. Off-by-one index**

```python
items = ["a", "b", "c"]
# ❌ items[len(items)] -> IndexError
# ✅ items[len(items) - 1] or simply items[-1]
```

**3. Copying with `=`**

```python
# ❌ backup = data          (same list, not a copy)
# ✅ backup = data.copy()   (or copy.deepcopy(data) for nested lists)
```

**4. `append` when you mean `extend`**

```python
# ❌ cart.append(["tea", "rice"])  -> [..., ['tea', 'rice']]
# ✅ cart.extend(["tea", "rice"])  -> [..., 'tea', 'rice']
```

**5. Removing a value that isn't there**

```python
# ❌ cart.remove("pizza")   -> ValueError
# ✅
if "pizza" in cart:
    cart.remove("pizza")
```

**6. `[[0] * 3] * 3` for a grid** → all rows are the same list (see section 7).

**7. Modifying a list while looping over it** → items get skipped (see section 9).

---

## 📋 Cheat sheet

| Task | Code |
|---|---|
| Create | `[]`, `[1, 2]`, `list("abc")`, `list(range(5))` |
| Length | `len(lst)` |
| First / last | `lst[0]`, `lst[-1]` |
| Slice | `lst[start:stop:step]`, `lst[::-1]` |
| Change item | `lst[i] = value` |
| Add one at end | `lst.append(x)` |
| Add at position | `lst.insert(i, x)` |
| Add many | `lst.extend(other)` or `lst += other` |
| Remove by value | `lst.remove(x)` (first match) |
| Remove by index | `lst.pop(i)` / `del lst[i]` |
| Remove last | `lst.pop()` |
| Empty it | `lst.clear()` |
| Position of value | `lst.index(x)` |
| How many | `lst.count(x)` |
| Sort in place | `lst.sort()`, `lst.sort(reverse=True)`, `lst.sort(key=len)` |
| New sorted list | `sorted(lst)` |
| Reverse in place | `lst.reverse()` |
| Shallow copy | `lst.copy()`, `lst[:]`, `list(lst)` |
| Deep copy | `copy.deepcopy(lst)` |
| Is it inside? | `x in lst` |
| Stats | `min(lst)`, `max(lst)`, `sum(lst)` |
| Unpack | `a, b = lst`, `first, *rest = lst` |
| Join strings | `", ".join(words)` |
| 2D access | `grid[row][col]` |

---

## 💼 Interview questions

**Q1. What is the difference between a list and a string?**
A: Both are ordered sequences that support indexing and slicing. A string holds only characters and is **immutable**. A list can hold any objects and is **mutable**.

**Q2. What's the difference between `sort()` and `sorted()`?**
A: `lst.sort()` sorts the list in place and returns `None`; it exists only for lists. `sorted(x)` works with any iterable and returns a **new** sorted list, leaving the original unchanged.

**Q3. What's the difference between `append()` and `extend()`?**
A: `append(x)` adds `x` as **one** item (even if `x` is a list). `extend(iterable)` adds **each** item of the iterable separately.

**Q4. What is a shallow copy vs a deep copy?**
A: A shallow copy (`lst.copy()`, `lst[:]`) creates a new outer list, but the inner objects are shared. A deep copy (`copy.deepcopy`) recursively copies all inner objects too, so changes to nested lists don't affect the original.

**Q5. What is the difference between `==` and `is`?**
A: `==` compares **values**. `is` checks whether two names point to the **same object** in memory. `[1] == [1]` is `True`, but `[1] is [1]` is `False`.

**Q6. What is the time complexity of `x in my_list`?**
A: O(n) — Python checks the items one by one. For fast membership tests on large data use a **set** (Day 9), which is O(1) on average.

---

## ✅ Checklist before moving on

- [ ] I can create a list in at least 4 different ways.
- [ ] I can use positive and negative indexes and slicing, including `[::-1]`.
- [ ] I can explain "mutable" with an example.
- [ ] I know the difference between `append`, `insert` and `extend`.
- [ ] I know the difference between `remove`, `pop` and `del`.
- [ ] I can explain `sort()` vs `sorted()` and why `x = x.sort()` is a bug.
- [ ] I understand aliasing (`b = a`) and can make a real copy.
- [ ] I can explain the shallow copy trap and fix it with `deepcopy`.
- [ ] I can create and loop over a 2D list (matrix).
- [ ] I can use `first, *rest = ...` unpacking.
- [ ] I finished the exercises and compared with the solutions.

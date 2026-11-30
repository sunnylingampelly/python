# Day 14 — Project 2: Personal Manager CLI + Week 2 Review

**Date:** Monday 14 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Review everything from Week 2: lists, tuples, sets, dicts, functions, lambda, recursion,
  closures, comprehensions and generators
- **Build a real program** of about 200–300 lines: a menu-driven *Personal Manager* with a
  To-Do list and a Contact book
- Practise splitting a big problem into **small functions**
- Validate user input so the program **never crashes**
- Take the review quiz (`review_quiz.md`)

### Plan for today

| Time | Activity |
|---|---|
| 30 min | Read the Week 2 recap below, try the snippets |
| 90 min | Build the project yourself (follow the step-by-step plan) |
| 15 min | Compare with `personal_manager.py` |
| 15 min | Do `review_quiz.md` |

> 🛑 **Important:** Build your own version FIRST. Only open `personal_manager.py` when you are
> finished or truly stuck for more than 20 minutes on one step. Struggling is where learning
> happens.

---

## Part 1 — Week 2 recap

### Lists (Day 8) — ordered, changeable

```python
fruits = ["apple", "banana"]
fruits.append("cherry")         # add to end
fruits.insert(0, "kiwi")        # add at position
fruits.remove("banana")         # remove by value
last = fruits.pop()             # remove + return last
print(fruits, last)             # ['kiwi', 'apple'] cherry
print(fruits[0], fruits[-1])    # kiwi apple
print(sorted([3, 1, 2]))        # [1, 2, 3]  (new list)
```

**Remember:** `list.sort()` changes the list and returns `None`; `sorted(list)` returns a new list.

### Tuples and sets (Day 9)

```python
point = (3, 4)                  # tuple: ordered, CANNOT change
x, y = point                    # unpacking
tags = {"python", "code", "python"}
print(tags)                     # {'python', 'code'}  set: no duplicates
a, b = {1, 2, 3}, {2, 3, 4}
print(a & b, a | b, a - b)      # {2, 3} {1, 2, 3, 4} {1}
```

Use a tuple for fixed data (coordinates, RGB colours); a set for "is it in here?" checks and removing duplicates.

### Dictionaries (Day 10) — key → value

```python
person = {"name": "Ana", "age": 30}
person["city"] = "Lima"                 # add / change
print(person.get("phone", "unknown"))   # unknown  (no KeyError)
for key, value in person.items():
    print(key, "=", value)
```

A **list of dicts** is a very common way to store records — exactly what today's project uses:

```python
tasks = [
    {"id": 1, "title": "Buy milk", "priority": "high", "done": False},
    {"id": 2, "title": "Read book", "priority": "low", "done": True},
]
```

### Functions (Day 11)

```python
def greet(name, greeting="Hello"):      # default value
    return f"{greeting}, {name}!"

def total(*numbers):                    # any number of positional args -> tuple
    return sum(numbers)

def show(**info):                       # any number of keyword args -> dict
    for k, v in info.items():
        print(k, v)

print(greet("Bob"))                     # Hello, Bob!
print(total(1, 2, 3))                   # 6
```

**Scope:** variables made inside a function are local. To change a global variable from inside
a function you need `global name` (use this rarely — today we use it once for a counter).

### Advanced functions (Day 12)

```python
square = lambda x: x * x
print(list(map(square, [1, 2, 3])))              # [1, 4, 9]
print(list(filter(lambda n: n > 1, [1, 2, 3])))  # [2, 3]
people = [("Ana", 30), ("Bob", 25)]
print(sorted(people, key=lambda p: p[1]))        # [('Bob', 25), ('Ana', 30)]

def factorial(n):                                # recursion
    return 1 if n <= 1 else n * factorial(n - 1)

def make_multiplier(k):                          # closure
    def multiply(x):
        return x * k
    return multiply
double = make_multiplier(2)
print(double(5))                                 # 10
```

### Comprehensions and generators (Day 13)

```python
evens = [n for n in range(10) if n % 2 == 0]
labels = ["big" if n > 5 else "small" for n in evens]
lengths = {w: len(w) for w in ["hi", "hello"]}
total = sum(n * n for n in range(100))           # generator expression

def countdown(n):
    while n > 0:
        yield n
        n -= 1
```

### Which data structure should I use?

| Need | Use |
|---|---|
| Ordered collection that changes | `list` |
| Fixed group of values | `tuple` |
| Unique items, fast "in" check | `set` |
| Look up a value by a name/key | `dict` |
| A table of records | `list` of `dict`s |

---

## Part 2 — The project: Personal Manager

### What you will build

A command-line program with a **main menu** and two **sub-menus**:

```
========== MAIN MENU ==========
1. To-Do list
2. Contact book
3. Summary
0. Exit
Choose an option:
```

### Requirements

**A) To-Do list**

1. **Add** a task with a title and a priority (`high`, `medium`, `low`). Every task gets a unique number (id).
2. **View** all tasks: show id, done mark `[x]` / `[ ]`, title and priority. Sort by priority (high first) and show how many are done, e.g. `1/3 done`.
3. **Complete** a task by its number.
4. **Delete** a task by its number (ask "Are you sure? y/n").
5. **Filter** tasks by priority.

**B) Contact book**

1. **Add** a contact with name, phone and email. No duplicate names.
2. **View** all contacts as a neat table, sorted by name.
3. **Search** by part of the name, phone or email (case-insensitive).
4. **Update** phone and/or email (pressing Enter keeps the old value).
5. **Delete** a contact (with confirmation).
6. **Validate** with string methods only:
   - Phone: may contain spaces, `-`, `(`, `)` and may start with `+`; after removing those it must be **7–15 digits**.
   - Email: exactly one `@`, text before it, a `.` in the part after it, no spaces.

**C) General**

- The program must **never crash** on bad input (letters instead of numbers, empty input, unknown menu options).
- Data is kept **in memory** only (lists and dicts). On Day 16 you'll save it to a JSON file.
- `0` always means "back" or "exit".

### How to store the data

```python
tasks = []        # list of dicts
contacts = []     # list of dicts
next_task_id = 1  # increases with each new task

# One task:
{"id": 1, "title": "Buy milk", "priority": "high", "done": False}
# One contact:
{"name": "Ravi Kumar", "phone": "+919876543210", "email": "ravi@mail.com"}
```

Why use an `id` instead of the position in the list? Because positions change when you delete
something, but an id never changes.

### Suggested function breakdown

Good programs are made of **small functions that each do one job**.

| Group | Function | Job |
|---|---|---|
| Input | `ask(prompt)` | `input()` + `.strip()` |
| | `ask_int(prompt)` | Return an int, or `None` if not a number |
| | `ask_priority()` | Loop until high/medium/low |
| To-Do | `add_task()` | Ask title + priority, append dict |
| | `show_tasks(task_list)` | Print tasks sorted by priority |
| | `find_task(task_id)` | Return the task dict or `None` |
| | `complete_task()` / `delete_task()` | Use `find_task` |
| | `filter_tasks()` | List comprehension on priority |
| | `todo_menu()` | Sub-menu loop |
| Contacts | `is_valid_phone(phone)` | Return `True`/`False` |
| | `is_valid_email(email)` | Return `True`/`False` |
| | `find_contact(name)` | Case-insensitive search |
| | `add_contact()`, `search_contacts()`, `update_contact()`, `delete_contact()` | |
| | `contacts_menu()` | Sub-menu loop |
| Main | `show_summary()` | Counts of tasks/contacts |
| | `main()` | Main menu loop |

### Step-by-step plan

Build and **run after every step**. Never write 200 lines and then run for the first time.

1. **Main menu skeleton.** A `while True` loop that prints the menu, reads a choice, and uses
   `match` (or `if/elif`) to print "To-Do chosen", "Contacts chosen", or exits on `0`. Test
   invalid input like `9` and `abc`.
2. **To-Do sub-menu skeleton.** `todo_menu()` with its own loop; `0` returns to the main menu.
3. **Add + view tasks.** Write `add_task()` and `show_tasks()`. Add 3 tasks and view them.
4. **Priority input.** Write `ask_priority()` that repeats until the answer is valid.
   Bonus: accept `h`, `m`, `l` as shortcuts using a dict.
5. **Find, complete, delete.** Write `find_task()` first, then use it in the other two.
   Write `ask_int()` so `abc` doesn't crash `int()`.
6. **Filter.** One list comprehension: `[t for t in tasks if t["priority"] == p]`, then reuse `show_tasks()`.
7. **Contacts sub-menu + add + view.** Same pattern as tasks.
8. **Validation.** Write `is_valid_phone()` and `is_valid_email()`. Test them alone first:
   ```python
   print(is_valid_phone("+91 98765 43210"))  # True
   print(is_valid_phone("12ab"))             # False
   print(is_valid_email("a@b.com"))          # True
   print(is_valid_email("a@@b.com"))         # False
   ```
9. **Search, update, delete contacts.**
10. **Summary** screen and final polish (nice formatting, friendly messages).

### Hints

<details>
<summary>Hint: reading a number safely (no try/except yet)</summary>

```python
text = input("Number: ").strip()
if text.isdigit():
    number = int(text)
else:
    print("Please type a number.")
```
(On Day 17 you'll learn `try/except ValueError`, which is the more common way.)
</details>

<details>
<summary>Hint: sorting tasks by priority</summary>

Strings sort alphabetically ("high" < "low" < "medium"), which is wrong. Map each priority to a
number and sort by it:
```python
order = {"high": 0, "medium": 1, "low": 2}
for t in sorted(tasks, key=lambda t: order[t["priority"]]):
    ...
```
Sorting by a tuple `(t["done"], order[t["priority"]])` puts unfinished tasks first
(`False` sorts before `True`).
</details>

<details>
<summary>Hint: cleaning a phone number</summary>

```python
for ch in " -()":
    phone = phone.replace(ch, "")
if phone.startswith("+"):
    phone = phone[1:]
valid = phone.isdigit() and 7 <= len(phone) <= 15
```
</details>

<details>
<summary>Hint: a menu with a dict of functions</summary>

Functions are objects, so you can store them in a dict:
```python
actions = {"1": add_task, "2": complete_task}
action = actions.get(choice)
if action:
    action()          # call it
else:
    print("Invalid choice")
```
</details>

<details>
<summary>Hint: changing a global counter inside a function</summary>

```python
next_task_id = 1
def add_task():
    global next_task_id
    ...
    next_task_id += 1
```
You do **not** need `global` for `tasks.append(...)`, because you change the list object, you
don't assign a new value to the name `tasks`.
</details>

### Testing your program

Try to break it! Type:
- letters where a number is expected
- an empty line
- a task number that doesn't exist
- a phone like `12ab` or an email like `ana@@x` or `ana@x`
- the same contact name twice, once in lowercase

Your program should show a friendly message every time and never print a red traceback.

**Tip:** you can test automatically by piping input in PowerShell (each `` `n `` is Enter):
```powershell
"1`n1`nBuy milk`nhigh`n2`n0`n0`n" | python personal_manager.py
```

### About the reference solution

Open `personal_manager.py` after you finish. Things to notice:
- Every function has a **docstring** explaining what it does.
- Validation functions **return** `True`/`False` and don't print; the calling function decides what to tell the user. This makes them easy to test.
- `ask()` handles the case where input suddenly ends (`EOFError`) so piped tests exit cleanly. You'll learn `try/except` properly on Day 17.
- The last lines are `if __name__ == "__main__": main()`. You'll learn exactly why tomorrow (Day 15). For now: it means "run `main()` when this file is run directly".

### Extension ideas (if you finish early)

1. **Due dates:** store a due date string like `"2026-12-20"` and show overdue tasks.
2. **Edit task title** and change priority.
3. **Undo** the last delete (keep the deleted item in a variable).
4. **Statistics:** percentage of tasks done, the most common email domain (use a dict to count).
5. **Groups/tags for contacts** stored as a set: `{"family", "work"}`; filter by tag.
6. **Search with partial matching for tasks** too.
7. **Save and load** — come back after Day 16 and save everything to `data.json`.
8. **Birthday reminders** — come back after Day 25 (`datetime`).

---

## ⚠️ Common mistakes

**1. Converting input to int without checking**
```python
n = int(input("Number: "))        # ❌ crashes on "abc"
text = input("Number: ")
if text.isdigit(): n = int(text)  # ✅
```

**2. Using the list position as the id**
```python
del tasks[number - 1]             # ❌ positions shift after a delete
task = find_task(number)          # ✅ search by a stable id
```

**3. Removing items from a list while looping over it**
```python
for t in tasks:
    if t["done"]:
        tasks.remove(t)           # ❌ skips items
tasks = [t for t in tasks if not t["done"]]   # ✅ build a new list
```

**4. Forgetting `global` when re-assigning a global number**
```python
def add_task():
    next_task_id += 1             # ❌ UnboundLocalError
```

**5. Case-sensitive comparisons**
```python
if name == contact["name"]:                     # ❌ "ana" != "Ana"
if name.lower() == contact["name"].lower():     # ✅
```

**6. One giant function.** If a function is longer than ~30 lines, split it.

---

## 📋 Cheat sheet (project patterns)

```python
# Menu loop
while True:
    choice = input("Choose: ").strip()
    match choice:
        case "1": do_something()
        case "0": break
        case _:   print("Invalid choice")

# Find a record
def find(items, key, value):
    for item in items:
        if item[key] == value:
            return item
    return None

# Filter records
high = [t for t in tasks if t["priority"] == "high"]

# Count records
done = sum(1 for t in tasks if t["done"])

# Aligned table output
print(f"{'Name':<20} {'Phone':<15}")
print(f"{c['name']:<20} {c['phone']:<15}")
```

---

## 💼 Interview questions

**Q1. Why split a program into many small functions?**
Each function does one job, so it is easier to read, test, reuse and fix. You can test
`is_valid_email()` alone without running the whole menu.

**Q2. Why store records as a list of dicts?**
A dict gives each field a clear name (`task["title"]` instead of `task[1]`), and a list keeps
many records in order. It also maps directly to JSON, which makes saving easy later.

**Q3. What's the difference between a function that prints and one that returns?**
A returning function gives a value back to the caller, who can use it in conditions or other
calculations. A printing function only shows text. Validation and calculation functions should
return; the UI code decides what to print.

**Q4. How do you avoid crashing on invalid user input?**
Check the input before using it (`str.isdigit()`, `in` a set of valid options), loop until it's
valid, and later (Day 17) use `try/except` around risky conversions.

**Q5. Why is changing a list while iterating over it a bug?**
The loop uses positions internally; removing an item shifts the rest, so the next item is
skipped. Build a new list with a comprehension or loop over a copy (`for t in tasks[:]`).

---

## ✅ Checklist before moving on

- [ ] I can explain when to use a list, tuple, set or dict
- [ ] I can write functions with default args, `*args` and `**kwargs`
- [ ] I can use `lambda` with `sorted`, `map`, `filter`
- [ ] I can write list/dict/set comprehensions and a simple generator
- [ ] My Personal Manager has working To-Do and Contact features
- [ ] My program does not crash on bad input
- [ ] I compared my code with `personal_manager.py` and wrote down 2 things to improve
- [ ] I scored at least 15/20 on `review_quiz.md`

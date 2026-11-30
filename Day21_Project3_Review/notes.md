# Day 21 — Project 3: Library Management System + Week 3 Review

**Date:** Monday 21 Dec 2026 · **Time:** ~2.5–3 hours

## 🎯 Today's goals

- Review everything from Week 3 (Days 15–20) in one place
- Design a real program with **several classes that work together**
- Use **dataclasses**, **custom exceptions**, **JSON persistence** and a **menu loop** in one project
- Practise turning a list of requirements into code, step by step
- Test yourself with `review_quiz.md`

📁 Files today:

| File | What it is |
|---|---|
| `notes.md` | This file: Week 3 recap + project guide |
| `library_system.py` | The **reference solution**. ⛔ Don't open it until you have built your own version! |
| `review_quiz.md` | 20 questions on Week 3, answers at the bottom |
| `library_data.json` | Created automatically the first time you run `library_system.py` (sample books and members). Delete it to start fresh. |

> ⏱️ Suggested plan: 30 min recap → 2 h building the project → 20 min quiz → compare with the reference.

---

## Part 1 — Week 3 recap

### Day 15: Modules, packages, pip, venv
```python
import math                    # whole module
from pathlib import Path       # one name
import datetime as dt          # alias

if __name__ == "__main__":     # runs only when the file is executed directly
    main()
```
- A **module** = one `.py` file. A **package** = a folder of modules (often with `__init__.py`).
- `pip install requests` installs from PyPI. `python -m venv .venv` creates a virtual environment; activate it in PowerShell with `.venv\Scripts\Activate.ps1`.
- `pip freeze > requirements.txt` saves your dependencies.

### Day 16: Files, CSV, JSON, pathlib
```python
from pathlib import Path
import json

DATA = Path(__file__).parent / "data.json"          # file next to the script

DATA.write_text(json.dumps({"a": 1}, indent=2), encoding="utf-8")
data = json.loads(DATA.read_text(encoding="utf-8"))

with open("notes.txt", "a", encoding="utf-8") as f:  # 'with' closes the file
    f.write("new line\n")
```
- JSON can store: dict, list, str, int, float, bool, None. **Not** dates, sets or your objects → convert them first (e.g. `date.isoformat()`, `asdict(obj)`).

### Day 17: Exceptions and logging
```python
class InsufficientFundsError(Exception):
    pass

try:
    value = int(text)
except ValueError as e:
    print("Not a number:", e)
else:
    print("Success")          # only if no exception
finally:
    print("Always runs")

import logging
logging.basicConfig(level=logging.INFO)
logging.info("Program started")
```
- Catch **specific** exceptions. Never use a bare `except:`.
- Create a **base exception** for your app and subclass it, so callers can catch "all my errors" at once.

### Day 18: OOP basics
```python
class Dog:
    def __init__(self, name):     # constructor
        self.name = name          # instance attribute
    def bark(self):               # method
        return f"{self.name}: Woof"
    def __repr__(self):
        return f"Dog({self.name!r})"
```

### Day 19: Inheritance, polymorphism, encapsulation, ABC
- `class Manager(Employee):` + `super().__init__(...)`
- Overriding, MRO (`Class.__mro__`), polymorphism ("same call, different behaviour"), duck typing
- `_internal` and `__mangled` names
- Composition ("has-a") vs inheritance ("is-a")
- `from abc import ABC, abstractmethod`

### Day 20: Advanced OOP
- Dunder methods: `__len__`, `__eq__`, `__lt__`, `__add__`, `__getitem__`, `__contains__`, `__iter__`, `__bool__`, `__call__`
- `@property` with a validating setter
- `@classmethod` (alternative constructors) and `@staticmethod`
- `@dataclass`, `field(default_factory=list)`, `frozen=True`, `order=True`, `asdict()`
- `Enum`

---

## Part 2 — The project: Library Management System 📚

### The story

A small city library still uses paper cards. They want a simple program where the librarian can:

1. See all books and how many copies are free
2. Search books by title, author or ISBN
3. Add new books
4. Register new members (each member gets an id like `M001`)
5. Lend a book to a member — the book is due back in **14 days**
6. Take a book back — if it is late, the member pays **0.50 EUR per day**
7. See which books are overdue
8. See the history of one member
9. Keep all data when the program closes (saved in `library_data.json`)

### Business rules (requirements)

| # | Rule | What should happen if broken |
|---|---|---|
| R1 | A book can only be lent if a copy is available | raise `BookNotAvailableError` |
| R2 | A member can have at most **3** books at the same time | raise `BorrowLimitError` |
| R3 | A member cannot borrow two copies of the same book | raise an error |
| R4 | Unknown ISBN / member id | raise `BookNotFoundError` / `MemberNotFoundError` |
| R5 | Two books cannot have the same ISBN | raise `DuplicateError` |
| R6 | Fine = days late × 0.50 EUR, never negative | calculated on return |
| R7 | Wrong user input (letters instead of a number, bad date) must **never crash** the program | ask again |
| R8 | Data is saved to JSON and loaded on start | if the file is missing or broken, start with sample data |

### Class design

Think about the **nouns** in the story: *book, member, loan, library*. These become classes. The **verbs** (lend, return, search, add) become methods.

```
+--------------------------+        +---------------------------+
|          Book            |        |          Member           |
|--------------------------|        |---------------------------|
| isbn: str                |        | member_id: str  ("M001")  |
| title: str               |        | name: str                 |
| author: str              |        | fines_paid: float         |
| year: int                |        +---------------------------+
| total_copies: int        |
| available_copies: int    |        +---------------------------+
|--------------------------|        |           Loan            |
| is_available (property)  |        |---------------------------|
+--------------------------+        | isbn: str                 |
                                    | member_id: str            |
                                    | borrow_date: date         |
                                    | due_date: date            |
                                    | return_date: date | None  |
                                    | fine: float               |
                                    |---------------------------|
                                    | is_active (property)      |
                                    | days_late(today)          |
                                    | to_dict() / from_dict()   |
                                    +---------------------------+

+---------------------------------------------------------------+
|                           Library                             |
|---------------------------------------------------------------|
| books:   dict[str, Book]      (isbn -> Book)       HAS many   |
| members: dict[str, Member]    (id -> Member)       HAS many   |
| loans:   list[Loan]                                HAS many   |
|---------------------------------------------------------------|
| add_book(book)            get_book(isbn)       search(text)   |
| register_member(name)     get_member(id)                      |
| borrow_book(member_id, isbn)   return_book(member_id, isbn)   |
| overdue_loans()   stats()                                     |
| save(path)   load(path)  <- classmethod                       |
+---------------------------------------------------------------+

Exceptions:
  LibraryError (base)
   ├── BookNotFoundError
   ├── MemberNotFoundError
   ├── BookNotAvailableError
   ├── BorrowLimitError
   ├── DuplicateError
   └── LoanNotFoundError
```

🔑 Notice:
- `Library` uses **composition** — it *has* books, members and loans. It does not inherit from `dict` or `list`.
- `Book`, `Member`, `Loan` are mostly data → **dataclasses** are perfect.
- Why a separate `Loan` class? Because a loan has its own data (dates, fine). Putting `due_date` inside `Book` would break when a book has 3 copies lent to 3 people.
- Keep **logic** (the rules) in `Library`, and **input/output** (`input()`, `print()`) in separate menu functions. Then the `Library` class can be tested without typing anything.

### Step-by-step build plan

Work in a new file, e.g. `my_library.py`. Run it after **every** step.

**Step 1 — Exceptions and data classes (20 min)**
Write `LibraryError` and its subclasses. Write `Book`, `Member` and `Loan` as dataclasses. Test quickly at the bottom of the file:
```python
b = Book("111", "Dune", "Frank Herbert", 1965, 2)
print(b)
```

**Step 2 — Library with books and members (20 min)**
Write `Library.__init__`, `add_book`, `get_book`, `register_member`, `get_member`, `search`. Test:
```python
lib = Library()
lib.add_book(b)
m = lib.register_member("Ana")
print(lib.search("dune"), m)
```

**Step 3 — Borrow and return (30 min)**
`borrow_book(member_id, isbn, today=None)`:
1. find member and book (they raise if missing)
2. check the rules R1–R3
3. `book.available_copies -= 1`
4. create a `Loan` with `due_date = today + timedelta(days=14)` and append it

`return_book(member_id, isbn, today=None)`:
1. find the active loan for this member + book
2. set `return_date`, compute the fine, `available_copies += 1`

💡 Giving `today` as a parameter (default `date.today()`) makes testing easy: you can pretend it's a different day!
```python
from datetime import date
loan = lib.borrow_book("M001", "111", today=date(2026, 12, 1))
loan = lib.return_book("M001", "111", today=date(2026, 12, 20))
print(loan.fine)   # 14 days allowed -> due 15 Dec -> 5 days late -> 2.5
```

**Step 4 — Save and load JSON (25 min)**
- `to_dict()` on the library: lists of `asdict(book)`, etc.
- Dates → strings with `.isoformat()`; strings → dates with `date.fromisoformat()`.
- `Library.load(path)` as a `@classmethod` that returns a new `Library`.
- Use `Path(__file__).parent / "library_data.json"` so the file is always next to your script, no matter which folder you run from.
- Wrap loading in `try/except (json.JSONDecodeError, KeyError, ...)`.

**Step 5 — Menu loop (30 min)**
```python
def main():
    lib = Library.load()
    while True:
        print_menu()
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        try:
            ...call the right function...
            lib.save()
        except LibraryError as e:
            print("Sorry:", e)
    lib.save()
```
Tip: a dictionary `{"1": ("List books", show_books), ...}` is cleaner than a long `if/elif` chain.

**Step 6 — Input validation (15 min)**
Write helpers `ask_int(prompt, min, max)` and `ask_date(prompt)` that loop until the input is valid. Try to break your program: type letters, empty lines, huge numbers, a wrong member id.

### Hints 💡

- Member ids: `f"M{number:03d}"` gives `M001`, `M002`, ...
- Case-insensitive search: compare `text.lower() in book.title.lower()`.
- `max(0, days)` makes sure a fine is never negative.
- `raise BookNotFoundError(...) from None` hides the original `KeyError` from the traceback, which is cleaner for users.
- When input ends (for example when you pipe a file into the program), `input()` raises `EOFError`. Catch it and exit nicely.
- Test the "late" logic by returning a book with a date in the future (the reference asks for a return date and uses today if you press Enter).

### How to test your program without typing everything

In PowerShell you can **pipe** input into a program. Each line is one answer:
```powershell
"1`n6`nM001`n978-0451524935`n0" | python library_system.py
```
(`` `n `` is a newline in PowerShell.)

### Extension ideas 🚀 (if you finish early)

1. **Reservations:** if a book is not available, a member can reserve it; when it comes back, it is held for them.
2. **Remove a member** (only if they have no active loans).
3. **Export a CSV report** of all loans with the `csv` module.
4. **Book categories** using an `Enum` (`FICTION`, `SCIENCE`, `HISTORY`...).
5. **Renew a loan** once for another 14 days, if no one has reserved the book.
6. **Unit tests** for `Library` (you'll learn this on Day 24!).
7. **Logging** of every borrow/return to `library.log`.
8. **Abstract `Item` class** with `Book` and `DVD` children (different loan periods and fines = polymorphism).

### Self-check: is your project good?

- [ ] Program never crashes, whatever I type
- [ ] Data is still there after closing and opening the program
- [ ] All 8 business rules work
- [ ] `Library` has no `input()` or `print()` inside it (logic separate from UI)
- [ ] Each function is short and does one thing
- [ ] Names are clear (`borrow_book`, not `bb`)

### Now compare with the reference

Open `library_system.py`. Look at:
- How the custom exceptions are caught **in one place** in `main()`
- `Loan.to_dict()` / `Loan.from_dict()` for date conversion
- `save()` writes to a temporary file first, then replaces the real file (no half-written file if the program crashes)
- `MENU` dictionary that maps keys to functions (functions are objects!)

It is fine if your solution looks different. There are many good designs.

---

## ⚠️ Common mistakes in this project

**1. Storing objects directly in JSON**
```python
# ❌ TypeError: Object of type Book is not JSON serializable
json.dumps(lib.books)
# ✅
json.dumps([asdict(b) for b in lib.books.values()])
```

**2. Storing `date` objects in JSON**
```python
# ❌ TypeError: Object of type date is not JSON serializable
# ✅ loan.due_date.isoformat()  ->  "2026-12-21"
#    date.fromisoformat("2026-12-21")  ->  date(2026, 12, 21)
```

**3. Relative file paths** — `open("library_data.json")` uses the folder you *run* from, not the script's folder. Use `Path(__file__).parent / "library_data.json"`.

**4. Catching everything** — `except Exception: pass` hides real bugs. Catch `LibraryError` and `ValueError`; let real bugs crash so you can fix them.

**5. Mixing logic and input** — `input()` inside `borrow_book()` makes it impossible to test and reuse.

**6. Forgetting to update copies** — borrowing must decrease `available_copies` and returning must increase it.

---

## 📋 Cheat sheet for the project

```python
from dataclasses import dataclass, field, asdict
from datetime import date, timedelta
from pathlib import Path
import json

DATA = Path(__file__).parent / "library_data.json"

due = date.today() + timedelta(days=14)
late_days = max(0, (returned - due).days)

date.isoformat()          # date -> "YYYY-MM-DD"
date.fromisoformat(s)     # "YYYY-MM-DD" -> date

class AppError(Exception): ...
class NotFound(AppError): ...

raise NotFound(f"No book {isbn!r}") from None

Book(**some_dict)         # dict -> dataclass (keys must match fields)
asdict(book)              # dataclass -> dict
```

---

## 💼 Interview questions (design questions are common!)

**Q1. How would you design a library system? Which classes would you create?**
A: Find the nouns: `Book`, `Member`, `Loan`, `Library`. Data classes for the entities; `Library` holds collections and enforces rules (composition). A separate `Loan` class stores dates and fines because one book can have many copies and many loans over time.

**Q2. Why create custom exceptions instead of using `ValueError` everywhere?**
A: They describe the problem precisely (`BookNotAvailableError`), callers can catch them selectively, and a common base class (`LibraryError`) lets you catch all app errors in one place while real bugs still show up.

**Q3. How do you save custom objects to JSON?**
A: Convert them to dicts/lists of basic types (e.g. `dataclasses.asdict`, dates with `.isoformat()`), dump with `json.dumps`, and rebuild them with a `from_dict` classmethod on load.

**Q4. Why separate the business logic from the user interface?**
A: So the logic can be tested automatically, reused (for example in a web app or GUI later), and changed without touching the menu code. This is the idea of "separation of concerns".

**Q5. Composition or inheritance for `Library` and its books?**
A: Composition: a library *has* books. Inheriting from `list` or `dict` would expose methods that break the rules (e.g. `append` without checking duplicates).

**Q6. How can you make code that depends on "today" testable?**
A: Pass the date as a parameter with a default (`today: date | None = None`). Tests can then use fixed dates.

---

## ✅ Checklist before moving on

- [ ] I completed the Week 3 recap and tried at least one snippet from each day
- [ ] I built my own library system (even a smaller version) **before** reading the reference
- [ ] My program saves and loads JSON correctly
- [ ] My program uses at least two custom exceptions
- [ ] I compared my design with `library_system.py` and wrote down 2 things I'd improve
- [ ] I answered all 20 questions in `review_quiz.md` and checked my answers
- [ ] I'm ready for Week 4: decorators, generators, testing! 🚀

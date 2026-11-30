# Day 30 — Capstone Project & What's Next

**Date:** Wednesday 30 Dec 2026 · **Time:** ~3 hours

## 🎯 Today's goals
- Read, run and understand a **complete multi-file application**: the **Personal Expense Tracker**
- See how the concepts of the last 29 days fit together in real code
- Learn **how to build** a project like this step by step (and how to extend it)
- Review the **30 key concepts** of the course
- Prepare for job interviews with **50 Python questions**
- Choose **what to learn next** and plan the next 30 days

> 🎉 **Congratulations!** If you are reading this after doing Days 1–29, you have learned more Python than many
> people who "know Python". Today is about putting it all together and looking forward.

---

## 1. Run the capstone first (15 min)

```
cd c:\python\30-days-python\Day30_Capstone\expense_tracker
python main.py demo          # add some sample data
python main.py report        # see the monthly report
python main.py               # play with the menu (0 = exit)
python -m unittest discover -s tests -v
```

Try to **break it**: type letters where it wants numbers, a negative amount, a date like `2026-13-40`,
an unknown category, press Enter on empty questions. It should always answer with a clear message and never crash.
That is what "production quality" feels like.

Read `expense_tracker/README.md` for every command.

---

## 2. Architecture

### 2.1 Files and responsibilities

```
                 ┌──────────────────────────────────────────────┐
   USER  ──────▶ │ main.py   argparse commands, picks what to do │
                 │ cli.py    interactive menu, asks & validates  │
                 └───────────────┬──────────────────────────────┘
                                 │ calls methods, catches ExpenseError
                 ┌───────────────▼───────────────┐      ┌──────────────────────────┐
                 │ services.py  ExpenseService   │ ───▶ │ reports.py               │
                 │  rules: totals, budgets,      │      │  text report, CSV,       │
                 │  alerts, search, validation   │      │  optional chart          │
                 └───────────────┬───────────────┘      └──────────────────────────┘
                                 │ Expense objects in / out
                 ┌───────────────▼───────────────┐
                 │ database.py ExpenseRepository │  ← the ONLY place with SQL
                 │  CRUD + budgets, generators   │
                 └───────────────┬───────────────┘
                                 │ sqlite3
                          ┌──────▼──────┐
                          │ expenses.db │
                          └─────────────┘

   models.py  (Expense, Category, exceptions, parse_date)  ← used by every layer
   utils.py   (@timed, logging, month_bounds, progress_bar) ← used by every layer
   tests/     (unittest, in-memory database)               ← tests every layer
```

### 2.2 Why split the code like this?

This is called **separation of concerns** (or a **layered architecture**):

| Layer | Knows about | Does NOT know about |
|---|---|---|
| `cli.py` / `main.py` | the user, `input()`, `print()`, command-line arguments | SQL |
| `services.py` | business rules (budgets, totals) | SQL, `print()`, `input()` |
| `database.py` | SQL and tables | the user, menus |
| `models.py` | what an expense *is* and what is valid | everything else |

Benefits:
- **Testable:** `services.py` has no `input()`/`print()`, so tests can call it directly with an in-memory DB.
- **Replaceable:** want a web app instead of a menu? Write a Flask/FastAPI layer that calls the **same** `ExpenseService`.
  Want PostgreSQL? Change only `database.py`.
- **Readable:** each file has one job and is under ~250 lines.

### 2.3 One request, step by step

`python main.py add 12.5 food "lunch"`:

1. `main.py` → `argparse` reads `amount=12.5, category="food", description="lunch"`.
2. `main()` opens `ExpenseRepository("expenses.db")` with a `with` block (closes the DB at the end).
3. `ExpenseService.add_expense(...)` (wrapped by `@timed`) creates an `Expense(...)`.
4. `Expense.__post_init__` validates: amount > 0, category is a real `Category`, description not empty, date OK.
   If something is wrong → raises `ValidationError`.
5. `ExpenseRepository.add()` runs a **parameterized** `INSERT` inside a transaction and sets `expense.id`.
6. The service checks the **budget** for that category and returns alerts.
7. `main.py` prints `Saved: #1 ...` and any alert. If a `ValidationError` happened, it prints `Error: ...` and exits with code 1.

---

## 3. How to build it yourself — the build order

Don't write everything at once. Professionals build in **small, working steps**:

| Step | What you build | Test it by... |
|---|---|---|
| 1 | `models.py`: `Category` enum + `Expense` dataclass with validation | creating good and bad `Expense` objects in the REPL |
| 2 | `database.py`: create tables, `add` + `get` | adding one expense to `:memory:` and reading it back |
| 3 | rest of CRUD: `iter_expenses`, `update`, `delete`, `search` | small unittest tests (`tests/`) |
| 4 | `services.py`: `add_expense`, `total_for_month`, `totals_by_category` | tests with fixed dates |
| 5 | budgets: `set_budget`, `budget_status`, `budget_alerts` | tests for ok / warning / over |
| 6 | `reports.py`: `text_report`, `export_csv` | print the report; open the CSV in Excel |
| 7 | `main.py`: argparse with `add`, `list`, `report` | run the commands in the terminal |
| 8 | `cli.py`: the menu with validation loops | pipe input; type wrong things on purpose |
| 9 | `utils.py`: `@timed` + logging, `--verbose` | `python main.py -v report` |
| 10 | polish: README, more tests, optional chart | ask a friend to use it without help |

> 💡 **Rule:** after each step, the program must **run**. Commit to Git after each step (see section 7).

## 4. Which day each concept came from

| Concept in the capstone | File | Day |
|---|---|---|
| variables, f-strings, string formatting (`:>9.2f`) | everywhere | 2, 4 |
| `if`/`elif`, `match` statement | `main.py` (`run_command`) | 5 |
| `while True` loop with `break`/`return`, retry loop | `cli.py` (`run`, `ask`) | 6 |
| lists, dicts, dict as a dispatch table, `dict \| dict` | `cli.py` (`actions`), `services.py` | 8, 10 |
| functions, default args, `**changes` | `services.update_expense` | 11 |
| `lambda`, `sorted(key=...)` | `services.top_expenses` | 12 |
| comprehensions | everywhere | 13 |
| modules, `if __name__ == "__main__"` | `main.py` | 15 |
| `pathlib`, `csv.DictWriter` | `reports.py` | 16 |
| custom exceptions, `raise ... from None`, `logging` | `models.py`, `utils.py` | 17 |
| classes, `__init__`, methods | all services/repository | 18 |
| exception class hierarchy (inheritance) | `models.py` | 19 |
| `@dataclass`, `@property`, `@classmethod`, `@staticmethod`, `__str__`, Enum | `models.py`, `services.py` | 20 |
| decorators with `functools.wraps` | `utils.timed` | 22 |
| context managers `__enter__` / `__exit__` | `ExpenseRepository` | 22 |
| generators, `yield`, `itertools.islice`, `defaultdict` | `database.iter_expenses`, `services` | 23 |
| type hints (`X \| None`, `ParamSpec`), `unittest` | everywhere, `tests/` | 24 |
| `datetime`, `calendar`, ISO dates | `models.parse_date`, `utils.month_bounds` | 25 |
| SQLite, parameterized queries, `GROUP BY`, transactions, repository pattern | `database.py` | 27 |
| optional `matplotlib` chart with `Agg` | `reports.save_category_chart` | 28 |
| `time.perf_counter` for timing | `utils.timed` | 29 |

## 5. How to extend it (ideas, easy → hard)

1. **Income tracking** — add an `Income` model and table; report shows "balance = income − expenses".
2. **Recurring expenses** — rent every month: a table of recurring items + a command that adds them for a month.
3. **Import from CSV** — the opposite of export: read a bank statement CSV (validate every row, report bad rows).
4. **Currencies** — store a currency per expense; convert with rates from a free API (Day 26) and cache them.
5. **Tags** — many-to-many table `expense_tags` (`JOIN`, Day 27).
6. **Data analysis** — load the DB into pandas with `pd.read_sql` (Day 28), plot spending per month.
7. **Web version** — a small Flask or FastAPI app that reuses `ExpenseService` (no changes to the core!).
8. **Multi-user** — a `users` table, a `user_id` foreign key, and passwords hashed with `hashlib`/`bcrypt`.

`exercises.md` has 5 guided extension challenges.

---

## 📚 Final review: 30 key concepts

| # | Concept | In one sentence |
|---|---|---|
| 1 | **Dynamic typing** | Variables are names pointing to objects; the *object* has the type, not the variable. |
| 2 | **Mutable vs immutable** | Lists/dicts/sets can change in place; ints/str/tuples cannot — "changing" them creates a new object. |
| 3 | **Truthiness** | `0`, `""`, `[]`, `{}`, `None`, `False` are false; almost everything else is true. |
| 4 | **f-strings** | `f"{value:>10.2f}"` formats values inside strings. |
| 5 | **Slicing** | `seq[start:stop:step]` works on strings, lists, tuples; `stop` is excluded. |
| 6 | **Lists vs tuples vs sets vs dicts** | ordered+mutable / ordered+immutable / unique+fast lookup / key→value. |
| 7 | **Comprehensions** | `[f(x) for x in xs if cond]` builds a list (also dict/set) in one readable line. |
| 8 | **Functions** | Reusable blocks; parameters can have defaults, `*args`, `**kwargs`, keyword-only args. |
| 9 | **Scope (LEGB)** | Names are looked up in Local, Enclosing, Global, Built-in order. |
| 10 | **First-class functions & lambda** | Functions are objects: pass them, return them, store them. |
| 11 | **Closures** | An inner function remembers variables from the function that created it. |
| 12 | **Modules & packages** | Files/folders you `import`; `if __name__ == "__main__":` runs code only when executed directly. |
| 13 | **Virtual environments & pip** | Each project gets its own isolated set of installed packages. |
| 14 | **Files & `with`** | `with open(...) as f:` always closes the file, even on errors. |
| 15 | **JSON & CSV** | Standard text formats to save and exchange data (`json`, `csv` modules). |
| 16 | **Exceptions** | `try/except/else/finally`; catch specific errors; create your own exception classes. |
| 17 | **Classes & objects** | A class is a blueprint; objects are instances with attributes and methods. |
| 18 | **Inheritance & polymorphism** | Child classes reuse and override parent behaviour; same method name, different behaviour. |
| 19 | **Encapsulation & properties** | Hide internals (`_name`), expose safe access with `@property`. |
| 20 | **Dunder methods** | `__str__`, `__repr__`, `__eq__`, `__len__`, `__iter__`… make your objects behave like built-ins. |
| 21 | **Dataclasses & ABCs** | `@dataclass` writes boilerplate for you; ABCs define required methods. |
| 22 | **Decorators** | A function that wraps another function to add behaviour (logging, timing, caching). |
| 23 | **Context managers** | Objects with `__enter__`/`__exit__` (or `@contextmanager`) for setup/cleanup. |
| 24 | **Iterators & generators** | `yield` produces values lazily, one at a time — memory efficient pipelines. |
| 25 | **Type hints & testing** | Hints document and check types; unittest/pytest prove the code works and keeps working. |
| 26 | **Regular expressions & datetime** | Patterns to search/validate text; date/time arithmetic, formatting and time zones. |
| 27 | **HTTP & APIs** | Request/response, methods, status codes, JSON; always use timeouts and handle errors. |
| 28 | **SQL & SQLite** | Tables, keys, `SELECT/JOIN/GROUP BY`, transactions; always parameterized queries. |
| 29 | **NumPy/Pandas/Matplotlib** | Vectorized arrays, DataFrames with `groupby`, charts with `savefig`. |
| 30 | **Concurrency** | Threads/asyncio for I/O-bound, processes for CPU-bound; the GIL; measure before optimizing. |

---

## 💼 50 Python interview questions with short answers

### 🟢 Beginner (1–17)

**1. What is Python?** A high-level, interpreted, dynamically typed, general-purpose language that focuses on readability. Used for web, data, automation, AI, scripting.

**2. What does "interpreted" mean for Python?** Source code is compiled to bytecode (`.pyc`) and executed by the Python virtual machine at runtime, not compiled to machine code ahead of time.

**3. What is dynamic typing?** Types are checked at runtime and belong to objects, not variables. `x = 1` then `x = "a"` is allowed.

**4. List vs tuple?** A list is mutable (`[]`), a tuple is immutable (`()`). Tuples can be dict keys and are slightly faster/lighter.

**5. What is a dictionary? Can keys be lists?** A mapping of unique keys to values, with very fast lookup. Keys must be hashable (immutable), so lists cannot be keys; tuples can.

**6. What is a set used for?** Storing unique items and fast membership tests (`x in s`), plus union/intersection/difference.

**7. `==` vs `is`?** `==` compares values; `is` compares identity (same object). Use `is` only for `None`, `True`, `False`.

**8. Mutable vs immutable types — examples?** Mutable: list, dict, set, most objects. Immutable: int, float, str, tuple, frozenset, bool.

**9. What are `*args` and `**kwargs`?** `*args` collects extra positional arguments into a tuple; `**kwargs` collects extra keyword arguments into a dict.

**10. What is the problem with a mutable default argument?** `def f(x=[])` — the same list is shared between calls. Use `def f(x=None)` and create the list inside.

**11. What is a list comprehension?** A compact way to build a list: `[x * 2 for x in nums if x > 0]`.

**12. `break` vs `continue` vs `pass`?** `break` exits the loop, `continue` skips to the next iteration, `pass` does nothing (placeholder).

**13. How do you handle exceptions?** With `try`/`except SpecificError`/`else`/`finally`. Catch specific exceptions, not bare `except:`.

**14. What does `with` do?** It uses a context manager that guarantees cleanup (closing files, releasing locks, committing transactions) even if an error occurs.

**15. What is `__name__ == "__main__"`?** True only when the file is run directly, not imported; used to put "script" code that should not run on import.

**16. What is PEP 8?** The official style guide: 4-space indents, `snake_case` functions, `PascalCase` classes, max ~79–99 char lines, etc.

**17. How do you install packages and why use a virtual environment?** `pip install name`. A venv (`python -m venv .venv`) isolates each project's dependencies and versions.

### 🟡 Intermediate (18–35)

**18. What are `self` and `__init__`?** `self` is the instance the method is called on; `__init__` initializes a new object's attributes.

**19. Class attribute vs instance attribute?** A class attribute is shared by all instances; an instance attribute belongs to one object (`self.x`).

**20. `@staticmethod` vs `@classmethod`?** A staticmethod gets no automatic first argument (a plain function in the class). A classmethod gets the class (`cls`) — used for alternative constructors.

**21. What is inheritance? What does `super()` do?** A class can extend another, reusing and overriding its methods. `super()` calls the parent class's implementation.

**22. What is polymorphism / duck typing?** Different objects respond to the same method call in their own way. Duck typing: "if it has the method, use it", regardless of its class.

**23. What are dunder (magic) methods?** Special methods like `__str__`, `__repr__`, `__len__`, `__eq__`, `__add__`, `__iter__` that let objects work with built-in syntax and functions.

**24. `__str__` vs `__repr__`?** `__str__` is a readable string for users (`print`). `__repr__` is an unambiguous string for developers, ideally valid code to recreate the object.

**25. What is `@property`?** It turns a method into an attribute-like access, allowing validation or computed values while keeping a simple interface.

**26. What is a dataclass?** A class decorated with `@dataclass` that auto-generates `__init__`, `__repr__`, `__eq__` (and more) from type-annotated fields.

**27. What is an abstract base class?** A class (from `abc.ABC`) with `@abstractmethod`s that cannot be instantiated; subclasses must implement those methods.

**28. What is a lambda? When to use it?** A small anonymous one-expression function: `lambda x: x * 2`. Good as a short `key=` for `sorted`, `max`, etc.

**29. What is a closure?** An inner function that remembers variables of its enclosing function even after that function has returned.

**30. Shallow copy vs deep copy?** A shallow copy (`list.copy()`, `copy.copy`) copies the outer container but shares inner objects. `copy.deepcopy` copies everything recursively.

**31. How does Python manage memory?** Reference counting plus a cyclic garbage collector; objects are freed when no references remain.

**32. What is the difference between `json.dump` and `json.dumps`?** `dump` writes to a file object; `dumps` returns a string. (Same for `load`/`loads`.)

**33. How do you read a large file without loading it all into memory?** Iterate over the file object line by line (`for line in f:`), or use generators/chunks.

**34. What is `enumerate` and `zip`?** `enumerate` gives `(index, item)` pairs; `zip` walks several iterables in parallel giving tuples.

**35. How do you sort a list of dicts by a key?** `sorted(items, key=lambda d: d["age"])` or `key=operator.itemgetter("age")`; add `reverse=True` for descending.

### 🔴 Advanced (36–50)

**36. What is a decorator? Write the basic shape.** A function that takes a function and returns a new one that adds behaviour:
`def deco(f):` → `@functools.wraps(f)` `def wrapper(*a, **kw): ...; return f(*a, **kw)` → `return wrapper`.

**37. Why use `functools.wraps`?** It copies the original function's name, docstring and metadata to the wrapper, so debugging and introspection still work.

**38. Iterator vs iterable vs generator?** An iterable can be looped over (`__iter__`). An iterator produces items with `__next__` and remembers its position. A generator is an easy way to make an iterator with `yield`.

**39. Generator vs list — when to use which?** Generators are lazy and use constant memory — good for big or infinite data and pipelines. Lists keep all items, allow indexing and multiple passes.

**40. What does `yield from` do?** It delegates to another iterable/generator, yielding all its values (`yield from range(3)`).

**41. How do you create a context manager?** A class with `__enter__`/`__exit__`, or a generator function decorated with `@contextlib.contextmanager` that `yield`s once.

**42. What is the GIL?** The Global Interpreter Lock lets only one thread run Python bytecode at a time in CPython. Threads help I/O-bound work; processes are needed for CPU-bound parallelism. Python 3.13+ offers an optional free-threaded build.

**43. Threads vs processes vs asyncio?** Threads: I/O-bound with blocking libraries. asyncio: many concurrent I/O tasks in one thread with `async`/`await`. Processes: CPU-bound work on multiple cores.

**44. What is `async`/`await`?** `async def` defines a coroutine; `await` pauses it until a result is ready, letting the event loop run other tasks meanwhile. Started with `asyncio.run()`.

**45. What is SQL injection and how do you prevent it in Python?** Malicious input that becomes part of an SQL command. Prevent it with parameterized queries: `cursor.execute("... WHERE name = ?", (name,))`.

**46. How do you test Python code? unittest vs pytest?** Write automated tests that assert expected behaviour. unittest is built in (classes, `self.assertEqual`); pytest is third-party with plain functions, `assert`, fixtures and a nicer output.

**47. What are type hints? Are they enforced?** Annotations like `def f(x: int) -> str:` that document types. Python does not enforce them at runtime; tools like mypy/pyright check them statically.

**48. What is `__slots__`?** A class attribute listing allowed instance attributes; it saves memory and prevents adding new attributes by mistake.

**49. How would you speed up slow Python code?** Measure first (cProfile, timeit). Then: better algorithms/data structures (sets, dicts), built-ins and comprehensions, caching (`lru_cache`), vectorization (NumPy/pandas), concurrency for I/O, multiprocessing for CPU, or C-extensions/Cython/PyPy as a last step.

**50. Explain `*` unpacking and the walrus operator.** `*` unpacks iterables (`first, *rest = items`, `f(*args)`); `**` unpacks dicts. The walrus `:=` assigns inside an expression: `if (n := len(data)) > 10: ...`.

---

## 🚀 What to learn next

You now have a strong base. The next step is to **specialize** — pick ONE path for the next 1–3 months.

### 🌐 Path 1 — Web development (backend)

| Learn | Why |
|---|---|
| **Flask** | small, simple framework — perfect first web app |
| **FastAPI** | modern, fast, uses type hints; great for REST APIs |
| **Django** | "batteries included": admin panel, ORM, auth — big websites |
| HTML/CSS basics, Jinja2 templates | to show pages |
| PostgreSQL + **SQLAlchemy** | real databases and ORM |
| Docker, deployment (Render, Railway, a VPS) | put your app online |

👉 First project: turn the expense tracker into a FastAPI REST API (`GET /expenses`, `POST /expenses`).

### 📊 Path 2 — Data analysis / data science

| Learn | Why |
|---|---|
| **pandas** in depth, Jupyter notebooks | the daily tool of data analysts |
| **SQL** in depth (window functions, CTEs) | most data lives in databases |
| Statistics basics (mean/median/std, distributions, A/B tests) | to draw correct conclusions |
| Visualization: matplotlib, **seaborn**, **plotly** | to communicate results |
| **scikit-learn** | machine learning: regression, classification, clustering |
| Later: polars, deep learning (PyTorch) | big data / AI |

👉 First project: analyze a public dataset from Kaggle and write a short report with 5 charts.

### 🤖 Path 3 — Automation & scripting

| Learn | Why |
|---|---|
| `pathlib`, `shutil`, `subprocess`, `argparse` in depth | file and system automation |
| **openpyxl** / **pandas** for Excel | automate office reports |
| **requests**, **BeautifulSoup**, **Selenium** / **Playwright** | web data and browser automation |
| `schedule` / Windows Task Scheduler / cron | run scripts automatically |
| Email (`smtplib`), Telegram/Slack bots | send results |
| **Typer** / **Rich** | beautiful command-line tools |

👉 First project: a script that downloads data every morning, builds an Excel report and emails it.

### 🧰 For every path: Git & GitHub (start this week!)

```
git init                      # start tracking a project
git add .                     # stage changes
git commit -m "Add budgets"   # save a snapshot
git log --oneline             # history
git branch feature-x          # work on something new safely
git remote add origin <url>   # connect to GitHub
git push -u origin main       # upload
```

- Make a **GitHub** account and push the expense tracker today. Add a `.gitignore` with `__pycache__/`, `.venv/`, `*.db`, `.env`.
- Write a good `README.md` for every project (what it does, how to run it, a screenshot).
- Your GitHub profile **is your CV** as a junior developer.

Also useful for everyone: **pytest**, a linter/formatter (**ruff**), a type checker (**mypy**), and reading other people's code.

### 💼 10 portfolio project ideas

| # | Project | Difficulty | Skills |
|---|---|---|---|
| 1 | **Password generator & strength checker** CLI | ⭐ Easy | strings, `secrets`, regex, argparse |
| 2 | **File organizer** — sorts Downloads into folders by type/date | ⭐ Easy | pathlib, shutil, datetime, logging |
| 3 | **Weather dashboard** — current weather + 5-day forecast for your city | ⭐⭐ Medium | API, env variables, JSON, matplotlib |
| 4 | **Habit tracker** with streaks and statistics | ⭐⭐ Medium | SQLite, dataclasses, datetime, tests |
| 5 | **Price tracker** — checks a product page daily and alerts on price drops | ⭐⭐ Medium | scraping (ethically), scheduling, email |
| 6 | **Quiz game** with questions from an API and a high-score table | ⭐⭐ Medium | API, OOP, JSON/SQLite, CLI or Tkinter |
| 7 | **Personal finance analysis** — import bank CSVs, categorize with rules, monthly charts | ⭐⭐⭐ Hard | pandas, regex, matplotlib, tests |
| 8 | **URL shortener web app** | ⭐⭐⭐ Hard | Flask/FastAPI, SQLite/PostgreSQL, HTML, deployment |
| 9 | **Async website status monitor** — checks 100 URLs concurrently, stores history, report | ⭐⭐⭐ Hard | asyncio/httpx, SQLite, logging, CLI |
| 10 | **Library/inventory REST API** with auth and tests, deployed online | ⭐⭐⭐⭐ Very hard | FastAPI, SQLAlchemy, pytest, Docker, Git |

---

## 🗓️ 30-day after-plan — keep the habit

The biggest danger now is **stopping**. Skills fade quickly without practice. Some simple rules:

1. **Code every day, even 20 minutes.** Consistency beats long weekend sessions. Use the same time every day.
2. **One small project per week.** Monday: plan. Tue–Fri: build. Weekend: README, tests, push to GitHub.
3. **Read code, not only tutorials.** Read the source of a small library or other people's GitHub projects.
4. **Solve 3 small puzzles a week** on Exercism, Codewars or LeetCode (easy level) — great for interviews.
5. **Teach what you learn.** Write a short note or blog post, or explain a topic to a friend. If you can explain it, you know it.
6. **Keep your `my_log.md`.** 3 lines a day: what I did, what was hard, what's next.
7. **Review this course.** Re-do the Day 7, 14, 21 projects and the capstone from memory in a month — you will be surprised.
8. **Use the docs.** `help(something)`, docs.python.org — reading documentation is a real developer skill.
9. **Don't fear errors.** Read the traceback from the bottom up; Google the last line; use the debugger (Day 24).
10. **Join a community** (Python Discord, local meetups, Reddit r/learnpython). Ask good questions: what you tried, the full error, a small example.

**A sample next 30 days:**

| Week | Focus | Output |
|---|---|---|
| 1 | Git & GitHub; put all course projects online | GitHub profile with 4 repos |
| 2 | Extend the capstone (2 challenges from `exercises.md`) | new features + tests |
| 3 | Start your chosen path (Flask / pandas / automation) | a "hello world" project |
| 4 | Build portfolio project #3 or #4 from the list | deployed or documented project |

> 🐍 "The expert in anything was once a beginner." — Keep going. You've got this!

---

## ✅ Checklist — course completed

- [ ] I ran the capstone, its tests, and tried to break it with bad input
- [ ] I can explain what each file of the capstone does and why the code is split this way
- [ ] I can follow one command (`add`) through all the layers
- [ ] I completed at least 2 challenges from `exercises.md`
- [ ] I can answer most of the 50 interview questions without looking
- [ ] I chose a learning path for the next month
- [ ] I created a GitHub account and pushed at least one project
- [ ] I wrote my after-plan in `my_log.md`

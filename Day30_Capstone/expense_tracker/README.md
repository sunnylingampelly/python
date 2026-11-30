# 💰 Personal Expense Tracker

A small but complete command-line app to record your spending, set monthly budgets, get alerts,
and create reports — built with **only the Python standard library** (matplotlib is optional for charts).

This is the **Day 30 capstone** of the 30-day Python course. It combines almost everything you learned.

---

## ▶️ How to run

Open a terminal **in this folder**:

```
cd c:\python\30-days-python\Day30_Capstone\expense_tracker
```

### Interactive menu

```
python main.py
```

```
----------- MENU -----------
  1. Add an expense
  2. Show recent expenses
  3. Search expenses
  4. Edit an expense
  5. Delete an expense
  6. Set a monthly budget
  7. Monthly report
  8. Export a month to CSV
  9. Save a chart (needs matplotlib)
  0. Exit
```

### Quick commands (argparse)

```
python main.py demo                          # add sample data to play with
python main.py add 12.5 food "lunch"         # add an expense (today)
python main.py add 40 transport "taxi" --date 2026-12-01
python main.py list --limit 5                # recent expenses
python main.py list --category food
python main.py report                        # this month's report
python main.py report --month 2026-11
python main.py budget food 300               # monthly budget for food
python main.py search coffee
python main.py delete 3
python main.py export december.csv --month 2026-12
python main.py --verbose report              # also shows timing logs from the @timed decorator
python main.py --help                        # help for everything
python main.py add --help                    # help for one command
```

Categories: `food, transport, housing, bills, health, entertainment, shopping, other`
(you can type a unique beginning, e.g. `tra` → transport).

Data is stored in **`expenses.db`** (SQLite), created automatically next to `main.py`.
Delete that file to start from zero. Use `--db other.db` to keep a separate database.
CSV exports and charts from the menu go into the **`exports/`** folder.

### Run the tests

```
python -m unittest discover -s tests -v
```

---

## 🗂️ Project structure

```
expense_tracker/
├── main.py        entry point: argparse commands, starts the menu
├── cli.py         interactive menu (input validation, never crashes on bad input)
├── services.py    business logic: totals, budgets, alerts, search  (no SQL, no print)
├── reports.py     text report, CSV export, optional matplotlib chart
├── database.py    SQLite repository: the ONLY file with SQL (CRUD)
├── models.py      Expense dataclass, Category enum, custom exceptions, parsing
├── utils.py       @timed decorator, logging setup, date helpers
└── tests/
    └── test_services.py   22 unittest tests (in-memory database)
```

**Layers** — each layer only talks to the one below it:

```
main.py / cli.py   (talks to the user)
        │
   services.py     (rules and calculations)      reports.py (formatting)
        │
   database.py     (SQL)
        │
   models.py       (data + validation)            utils.py (helpers for everyone)
```

---

## 🧠 Python concepts used

| Concept | Where |
|---|---|
| `dataclass`, `__post_init__`, `@property`, `frozen=True` | `models.Expense`, `services.BudgetStatus` |
| `Enum` (`StrEnum`) + `@classmethod` | `models.Category` |
| Custom exception hierarchy | `ExpenseError` → `ValidationError`, `NotFoundError` |
| Decorator with `functools.wraps` | `utils.timed` |
| `logging` | `utils.setup_logging`, `--verbose` |
| Context manager (`__enter__` / `__exit__`) | `ExpenseRepository` |
| Generators + `itertools.islice` | `ExpenseRepository.iter_expenses`, `ExpenseService.recent` |
| `sqlite3`, parameterized queries, `GROUP BY`, upsert | `database.py` |
| `csv.DictWriter`, `pathlib` | `reports.export_csv` |
| `datetime`, `calendar` | `models.parse_date`, `utils.month_bounds` |
| `argparse` subcommands, `match` statement | `main.py` |
| Dependency injection (`input_func`) for testing | `cli.ExpenseCLI` |
| Optional third-party import | `reports.save_category_chart` |
| Type hints everywhere | all files |
| `unittest`, `subTest`, `setUp`/`tearDown`, temp dirs | `tests/test_services.py` |

# Day 30 — Capstone Extension Challenges

Work inside `expense_tracker/`. For each challenge:
1. Read the relevant files first.
2. Make the change **in the right layer** (SQL only in `database.py`, rules in `services.py`, input/output in `cli.py`/`main.py`).
3. **Add tests** in `tests/test_services.py` and run `python -m unittest discover -s tests -v`.
4. Run the app and try bad input on purpose.

There are no solutions for these — they are real-world tasks. Compare your design with the existing code style.

---

## 🟢 Challenge 1 — Yearly summary command

Add `python main.py year --year 2026` that prints one line per month with the total and a text bar,
plus the year total and the most expensive month.

```
2026-01      0.00 [--------------------]
...
2026-11    457.79 [####################]
2026-12    120.00 [#####---------------]
Total 2026: 577.79 | Most expensive month: 2026-11
```

**Hints:** `ExpenseService.monthly_totals()` already exists. Use `utils.progress_bar(value / max_value)`.
Add a sub-parser in `build_parser()` and a new `case` in `run_command()`.
**Test:** `monthly_totals` with expenses in two months; the "most expensive month" logic (put it in `services.py`!).

---

## 🟡 Challenge 2 — Import expenses from CSV

Add `python main.py import bank.csv` that reads a CSV with columns `date,category,amount,description`
(the same format as the export) and adds every valid row.

- Invalid rows (bad date, negative amount, unknown category) must **not** stop the import.
  Collect them and print a summary: `Imported 18 rows, skipped 2: line 4 (Amount must be greater than 0.), line 9 (...)`.
- Bonus: the whole import is **one transaction** — add an option `--strict` that imports nothing if any row is bad.

**Hints:** `csv.DictReader`, `enumerate(reader, start=2)` for line numbers, catch `ValidationError` per row.
Put the reading in `reports.py` (or a new `importers.py`) and the "add many" logic in `services.py`.
**Test:** write a temporary CSV with `tempfile` with 3 good rows and 1 bad row.

---

## 🟡 Challenge 3 — Recurring expenses

Rent, subscriptions and the gym repeat every month. Add:

- a table `recurring (id, amount, category, description, day_of_month)` in `database.py`
- `python main.py recurring add 700 housing "Rent" --day 1`
- `python main.py recurring list`
- `python main.py recurring apply --month 2026-12` → adds each recurring item as an expense on that day of the month,
  **but only once**: running it twice for the same month must not create duplicates.

**Hints:** for "only once", store applied months in another table `recurring_applied (recurring_id, month)` with a
`PRIMARY KEY (recurring_id, month)` and catch `sqlite3.IntegrityError`, or check before inserting.
What happens with `--day 31` in February? (Use `calendar.monthrange` and pick the last day.)
**Test:** apply twice → the number of expenses does not change the second time.

---

## 🔴 Challenge 4 — Spending insights with pandas (optional dependency)

Add `python main.py insights` that loads all expenses into a pandas DataFrame and prints:

- average spending per weekday (Monday…Sunday)
- the category that grew the most compared to the previous month (in %)
- the 3 most frequent descriptions
- and saves a 2×1 subplot chart (monthly totals line + category bar) into `exports/insights.png`

If pandas or matplotlib is not installed, print `Install with: pip install pandas matplotlib` and return exit code 0.

**Hints:** `pd.read_sql("SELECT * FROM expenses", repo.conn, parse_dates=["spent_on"])`,
`df["spent_on"].dt.day_name()`, `groupby`, `pct_change()`. Keep the pandas code in a **new module** `insights.py`
and import it *inside* the command, so the rest of the app works without pandas.
**Test:** use `unittest.skipUnless` to skip the pandas test when pandas is missing.

---

## 🔴 Challenge 5 — A tiny REST API (stretch goal)

Expose the same `ExpenseService` over HTTP — **without changing** `services.py` or `database.py`.

Option A (no installs): use `http.server` from the standard library to answer:
- `GET /expenses?limit=5` → JSON list
- `GET /report?month=2026-12` → JSON with total and totals by category
- `POST /expenses` with a JSON body → creates an expense, returns `201` and the new expense, or `400` with
  `{"error": "..."}` for a `ValidationError`

Option B (recommended if you choose the web path): `pip install fastapi uvicorn` and build the same endpoints with
FastAPI (it gives you automatic docs at `/docs`).

**Hints:** convert with `Expense.to_dict()` and `json.dumps`; status codes from Day 26 (200, 201, 400, 404).
Test it with `urllib.request` or `requests` from another terminal, or `curl`.
**Why this matters:** if you can add a whole new interface without touching the core, your architecture is good.
That is the main lesson of this capstone.

---

### ✅ When you finish a challenge

- [ ] All old and new tests pass
- [ ] The app never shows a traceback for bad input
- [ ] `README.md` in `expense_tracker/` documents the new command
- [ ] You committed the change to Git with a clear message (e.g. `Add CSV import with error report`)

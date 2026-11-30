# Day 27 — Databases with SQLite

**Date:** Sunday 27 Dec 2026 · **Time:** ~3 hours

## 🎯 Today's goals
- Understand what a **database** is and why we use one instead of CSV/JSON files
- Learn the words: **table, row, column, primary key, foreign key, schema**
- Use Python's built-in `sqlite3` module: `connect`, `cursor`, `execute`, `commit`, `close`
- Write SQL: `CREATE TABLE`, `INSERT`, `SELECT` (`WHERE`, `ORDER BY`, `LIMIT`), `UPDATE`, `DELETE`
- Use **parameterized queries** and understand **SQL injection**
- Summarise data with `COUNT`, `SUM`, `AVG`, `MIN`, `MAX` and `GROUP BY`
- Combine tables with `JOIN`
- Use **transactions** (`commit` / `rollback`) and `with` blocks
- Build a small **repository class** with CRUD methods
- Know what an **ORM** (SQLAlchemy) is

---

## 1. What is a database?

A **database** is an organised place to store data so you can **find, change and combine** it quickly and safely.

You already saved data in JSON and CSV files (Day 16). That works for small data, but:

| Problem with files | Database solution |
|---|---|
| To find one item you must read the whole file | Fast search with indexes |
| Two programs writing at the same time can corrupt the file | Safe concurrent access, locking |
| If the program crashes halfway, data is half-written | **Transactions**: all or nothing |
| Hard to combine data ("orders of customers from Paris") | `JOIN` in one query |
| No rules ("price must be a number") | Types and **constraints** |

> **Analogy:** a JSON file is a notebook. A database is a library with a librarian: shelves (tables),
> an index card for every book, and rules about who can borrow what.

### Relational databases and SQL

A **relational database** stores data in **tables** that can be linked together.
**SQL** (Structured Query Language, say "S-Q-L" or "sequel") is the language to talk to them.
SQL is the same idea in SQLite, PostgreSQL, MySQL, SQL Server… so what you learn today works everywhere.

**SQLite** is a small database engine that keeps the whole database in **one file**. It is built into Python
(`import sqlite3`), needs no server and no installation. It is used in every phone, every browser and many apps.

---

## 2. Tables, rows, columns, keys

```
Table: customers                          Table: orders
┌────┬─────────┬────────┐                 ┌────┬─────────────┬─────────┬────────┐
│ id │ name    │ city   │                 │ id │ customer_id │ product │ amount │
├────┼─────────┼────────┤                 ├────┼─────────────┼─────────┼────────┤
│ 1  │ Ana     │ Paris  │ ◀───────┐       │ 1  │ 1           │ Laptop  │ 999.0  │
│ 2  │ Ben     │ Berlin │         └────── │ 2  │ 1           │ Mouse   │ 25.0   │
│ 3  │ Chen    │ Paris  │ ◀────────────── │ 3  │ 3           │ Desk    │ 300.0  │
└────┴─────────┴────────┘                 └────┴─────────────┴─────────┴────────┘
  ▲ primary key                                 ▲ foreign key -> customers.id
```

- **Table** = one kind of thing (customers, orders). Like a sheet in Excel.
- **Column** (field) = one property, with a type (`name TEXT`).
- **Row** (record) = one item (one customer).
- **Primary key** = a column that **uniquely** identifies each row (`id`). Never repeats, never empty.
- **Foreign key** = a column that **points to** a primary key in another table (`orders.customer_id → customers.id`).
  This is the "relation" in "relational".
- **Schema** = the design: which tables, which columns, which types.

### SQLite types

| SQLite type | Python type |
|---|---|
| `INTEGER` | `int` |
| `REAL` | `float` |
| `TEXT` | `str` |
| `BLOB` | `bytes` |
| `NULL` | `None` |

There is no real `BOOLEAN` or `DATE` type: store booleans as `0/1` and dates as ISO text (`'2026-12-27'`).

---

## 3. Connecting with `sqlite3`

```python
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "shop.db"

conn = sqlite3.connect(DB_PATH)      # creates the file if it does not exist
cur = conn.cursor()                  # a cursor runs SQL and holds results
cur.execute("SELECT sqlite_version()")
print(cur.fetchone())                # ('3.50.4',)  - version may differ
conn.close()                         # always close when done
```

- `sqlite3.connect(":memory:")` → a temporary database **in RAM** (perfect for tests and practice).
- You can call `conn.execute(...)` directly — it creates a cursor for you.

---

## 4. `CREATE TABLE`

```python
conn.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id    INTEGER PRIMARY KEY AUTOINCREMENT,
        name  TEXT    NOT NULL,
        email TEXT    UNIQUE,
        city  TEXT    DEFAULT 'Unknown'
    )
""")
conn.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER NOT NULL REFERENCES customers(id),
        product     TEXT    NOT NULL,
        amount      REAL    CHECK (amount > 0),
        created     TEXT    DEFAULT CURRENT_DATE
    )
""")
```

**Constraints** (rules):
- `PRIMARY KEY` — unique id. `INTEGER PRIMARY KEY` gets numbers automatically.
- `NOT NULL` — must have a value.
- `UNIQUE` — no two rows with the same value.
- `DEFAULT x` — value used when you don't give one.
- `CHECK (...)` — custom rule.
- `REFERENCES table(col)` — foreign key.

⚠️ SQLite checks foreign keys only if you turn it on, once per connection:
`conn.execute("PRAGMA foreign_keys = ON")`

`DROP TABLE IF EXISTS customers` deletes a table (and all its data!).

---

## 5. `INSERT` and parameterized queries

```python
conn.execute(
    "INSERT INTO customers (name, email, city) VALUES (?, ?, ?)",
    ("Ana", "ana@mail.com", "Paris"),
)
conn.commit()     # SAVE the changes!
```

The `?` are **placeholders**. You give the values separately as a tuple. `sqlite3` puts them in safely.

You can also use **named** placeholders with a dict:

```python
conn.execute(
    "INSERT INTO customers (name, city) VALUES (:name, :city)",
    {"name": "Ben", "city": "Berlin"},
)
```

**Many rows at once** with `executemany`:

```python
people = [("Chen", "chen@mail.com", "Paris"), ("Dina", "dina@mail.com", "Rome")]
conn.executemany("INSERT INTO customers (name, email, city) VALUES (?, ?, ?)", people)
conn.commit()
```

**The new id:**

```python
cur = conn.execute("INSERT INTO customers (name) VALUES (?)", ("Eve",))
cur.lastrowid      # 5
```

⚠️ A tuple with one item needs a comma: `("Eve",)` — not `("Eve")`.

### 🔥 SQL injection — why `?` matters

Never build SQL with f-strings or `+` using user input:

```python
name = input("Name: ")                     # the user types:  x' OR '1'='1
sql = f"SELECT * FROM users WHERE name = '{name}'"
# SELECT * FROM users WHERE name = 'x' OR '1'='1'    <- '1'='1' is always true!
# The attacker sees ALL users. Worse inputs could delete tables.
```

✅ Always use placeholders:

```python
conn.execute("SELECT * FROM users WHERE name = ?", (name,))
# The input is treated as plain DATA, never as SQL code. Safe.
```

> **Analogy:** an f-string lets the stranger **write part of your letter**. A placeholder only lets them fill in a box on a form.

Placeholders work for **values** only. Table and column names cannot be `?` — if you must make those dynamic,
check them against a fixed list (a "whitelist").

---

## 6. `SELECT` — reading data

```python
cur = conn.execute("SELECT id, name, city FROM customers")
cur.fetchall()     # [(1, 'Ana', 'Paris'), (2, 'Ben', 'Berlin'), ...]  all rows, list of tuples
```

| Method | Returns |
|---|---|
| `cur.fetchone()` | the next row (a tuple) or `None` |
| `cur.fetchmany(n)` | a list of up to n rows |
| `cur.fetchall()` | a list of all remaining rows |
| `for row in cur:` | loop over rows one by one (memory friendly) |

### `WHERE`, `ORDER BY`, `LIMIT`

```sql
SELECT name, city FROM customers WHERE city = 'Paris';
SELECT * FROM orders WHERE amount >= 100 AND product != 'Desk';
SELECT * FROM customers WHERE city IN ('Paris', 'Rome');
SELECT * FROM customers WHERE name LIKE 'A%';          -- starts with A (% = any text, _ = one char)
SELECT * FROM orders WHERE amount BETWEEN 20 AND 500;
SELECT * FROM customers WHERE email IS NULL;           -- NOT  "= NULL"
SELECT * FROM orders ORDER BY amount DESC;             -- biggest first (ASC is default)
SELECT * FROM orders ORDER BY amount DESC LIMIT 3;     -- top 3
SELECT * FROM orders LIMIT 10 OFFSET 20;               -- page 3 of 10
SELECT DISTINCT city FROM customers;                   -- unique values
SELECT name AS customer_name FROM customers;           -- rename a column in the result
```

In Python:

```python
rows = conn.execute(
    "SELECT name FROM customers WHERE city = ? ORDER BY name LIMIT ?", ("Paris", 10)
).fetchall()
# [('Ana',), ('Chen',)]
```

---

## 7. Aggregate functions and `GROUP BY`

| Function | Meaning |
|---|---|
| `COUNT(*)` | number of rows |
| `SUM(col)` | total |
| `AVG(col)` | average |
| `MIN(col)` / `MAX(col)` | smallest / largest |

```python
conn.execute("SELECT COUNT(*), SUM(amount), AVG(amount) FROM orders").fetchone()
# (3, 1324.0, 441.333...)
```

**`GROUP BY`** = make groups, then aggregate **each group**:

```sql
SELECT city, COUNT(*) AS n FROM customers GROUP BY city ORDER BY n DESC;
-- Paris | 2
-- Berlin| 1
```

**`HAVING`** filters **groups** (while `WHERE` filters **rows** before grouping):

```sql
SELECT customer_id, SUM(amount) AS total
FROM orders
GROUP BY customer_id
HAVING total > 500;
```

Order of writing a query: `SELECT … FROM … JOIN … WHERE … GROUP BY … HAVING … ORDER BY … LIMIT …`

---

## 8. `JOIN` — combining tables

```sql
SELECT customers.name, orders.product, orders.amount
FROM orders
JOIN customers ON orders.customer_id = customers.id;
-- Ana  | Laptop | 999.0
-- Ana  | Mouse  | 25.0
-- Chen | Desk   | 300.0
```

Use short **aliases** to type less: `FROM orders o JOIN customers c ON o.customer_id = c.id`.

| JOIN type | Keeps |
|---|---|
| `JOIN` (= `INNER JOIN`) | only rows that match in **both** tables |
| `LEFT JOIN` | **all** rows of the left table; `NULL` where no match |

```sql
-- every customer and how much they spent (also customers with no orders)
SELECT c.name, COALESCE(SUM(o.amount), 0) AS spent
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
GROUP BY c.id
ORDER BY spent DESC;
```

`COALESCE(x, 0)` means "x, or 0 if x is NULL".

---

## 9. `UPDATE` and `DELETE`

```python
cur = conn.execute("UPDATE customers SET city = ? WHERE id = ?", ("Madrid", 2))
cur.rowcount      # 1   -> number of rows changed
conn.execute("DELETE FROM orders WHERE amount < ?", (30,))
conn.commit()
```

⚠️⚠️ **Never forget `WHERE`!** `DELETE FROM orders` deletes **every** order. `UPDATE customers SET city='X'` changes **every** customer.

---

## 10. Transactions: `commit` and `rollback`

A **transaction** is a group of changes that must happen **all together or not at all**.

> **Analogy:** a bank transfer — take €100 from Ana **and** give €100 to Ben. If the program crashes after the first step,
> the money must not disappear. With a transaction, either both steps happen or neither.

- `conn.commit()` → make the changes permanent.
- `conn.rollback()` → cancel all changes since the last commit.
- If you close without committing, the changes are **lost**.

```python
try:
    conn.execute("UPDATE accounts SET balance = balance - 100 WHERE name = 'Ana'")
    conn.execute("UPDATE accounts SET balance = balance + 100 WHERE name = 'Ben'")
    conn.commit()
except sqlite3.Error:
    conn.rollback()
    raise
```

### The connection as a context manager

`with conn:` commits automatically if the block succeeds, and **rolls back** if an exception happens:

```python
with conn:                                   # transaction
    conn.execute("UPDATE accounts SET balance = balance - 100 WHERE name = 'Ana'")
    conn.execute("UPDATE accounts SET balance = balance + 100 WHERE name = 'Ben'")
# committed here (or rolled back on error)
```

⚠️ `with conn:` does **NOT close** the connection! To close automatically use `contextlib.closing`:

```python
from contextlib import closing
with closing(sqlite3.connect(DB_PATH)) as conn:
    with conn:
        conn.execute(...)
# committed AND closed
```

Common errors to catch: `sqlite3.IntegrityError` (UNIQUE / NOT NULL / CHECK / foreign key broken),
`sqlite3.OperationalError` (SQL typo, missing table), and their parent `sqlite3.Error`.

---

## 11. `row_factory` — rows like dicts

By default rows are tuples: `row[1]`. Hard to read! Use `sqlite3.Row`:

```python
conn.row_factory = sqlite3.Row
row = conn.execute("SELECT id, name, city FROM customers WHERE id = 1").fetchone()
row["name"]        # 'Ana'
row[1]             # 'Ana'   (index still works)
dict(row)          # {'id': 1, 'name': 'Ana', 'city': 'Paris'}
row.keys()         # ['id', 'name', 'city']
```

---

## 12. A repository class (CRUD)

**CRUD** = **C**reate, **R**ead, **U**pdate, **D**elete. A **repository** is a class that hides all SQL behind
nice methods. The rest of your program works with Python objects and never sees SQL.

```python
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    year: int
    id: int | None = None

class BookRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("""CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY, title TEXT NOT NULL, author TEXT NOT NULL, year INTEGER)""")

    def add(self, book: Book) -> Book:                                   # Create
        with self.conn:
            cur = self.conn.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
                                    (book.title, book.author, book.year))
        book.id = cur.lastrowid
        return book

    def get(self, book_id: int) -> Book | None:                          # Read one
        row = self.conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        return Book(**dict(row)) if row else None

    def list_all(self) -> list[Book]:                                    # Read many
        return [Book(**dict(r)) for r in self.conn.execute("SELECT * FROM books ORDER BY year")]

    def update(self, book: Book) -> bool:                                # Update
        with self.conn:
            cur = self.conn.execute("UPDATE books SET title=?, author=?, year=? WHERE id=?",
                                    (book.title, book.author, book.year, book.id))
        return cur.rowcount == 1

    def delete(self, book_id: int) -> bool:                              # Delete
        with self.conn:
            cur = self.conn.execute("DELETE FROM books WHERE id = ?", (book_id,))
        return cur.rowcount == 1
```

Why this is good: if one day you change SQLite to PostgreSQL, you change **only** this class. You will use this
pattern in the Day 30 capstone.

---

## 13. ORMs — a short look at SQLAlchemy

An **ORM** (Object-Relational Mapper) lets you work with classes instead of writing SQL. The most popular in Python
is **SQLAlchemy** (`pip install sqlalchemy`); Django has its own ORM.

```python
# Just to recognise it - you don't need to run this today
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

class Base(DeclarativeBase): pass

class Customer(Base):
    __tablename__ = "customers"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))

engine = create_engine("sqlite:///shop.db")
Base.metadata.create_all(engine)
with Session(engine) as session:
    session.add(Customer(name="Ana"))
    session.commit()
    print(session.scalars(select(Customer).where(Customer.name == "Ana")).all())
```

👍 Learn **plain SQL first** (today). ORMs are easier to use well when you understand the SQL they generate.

**Tools:** install **DB Browser for SQLite** (free) to open `.db` files and look at your tables visually.

---

## ⚠️ Common mistakes

**1. Forgetting `commit()`**
```python
# ❌ the data disappears when the program ends
conn.execute("INSERT INTO customers (name) VALUES (?)", ("Ana",))
conn.close()
# ✅
conn.execute("INSERT INTO customers (name) VALUES (?)", ("Ana",))
conn.commit()          # or use: with conn:
```

**2. f-strings in SQL (SQL injection)**
```python
# ❌
conn.execute(f"SELECT * FROM users WHERE name = '{name}'")
# ✅
conn.execute("SELECT * FROM users WHERE name = ?", (name,))
```

**3. One-item tuple without comma**
```python
# ❌ ("Ana") is just a string -> "Incorrect number of bindings supplied"
conn.execute("SELECT * FROM customers WHERE name = ?", ("Ana"))
# ✅
conn.execute("SELECT * FROM customers WHERE name = ?", ("Ana",))
```

**4. `= NULL` instead of `IS NULL`**
```sql
-- ❌ never true
SELECT * FROM customers WHERE email = NULL;
-- ✅
SELECT * FROM customers WHERE email IS NULL;
```

**5. `UPDATE` / `DELETE` without `WHERE`** → changes every row. Write the `WHERE` first!

**6. Thinking `with conn:` closes the connection** → it only commits/rolls back. Call `conn.close()` or use `closing()`.

**7. Using `WHERE` to filter aggregated values**
```sql
-- ❌ error: misuse of aggregate
SELECT city, COUNT(*) FROM customers WHERE COUNT(*) > 1 GROUP BY city;
-- ✅
SELECT city, COUNT(*) FROM customers GROUP BY city HAVING COUNT(*) > 1;
```

**8. Expecting foreign keys to be checked** → run `PRAGMA foreign_keys = ON` on every connection.

---

## 📋 Cheat sheet

```python
import sqlite3
conn = sqlite3.connect("file.db")         # or ":memory:"
conn.row_factory = sqlite3.Row            # rows like dicts
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.execute(sql, (a, b))           # ? placeholders ALWAYS
conn.executemany(sql, list_of_tuples)
cur.fetchone()  cur.fetchall()  cur.fetchmany(n)  for row in cur:
cur.lastrowid   cur.rowcount
conn.commit()   conn.rollback()   conn.close()
with conn: ...                            # transaction (commit / rollback)
except sqlite3.IntegrityError / sqlite3.OperationalError / sqlite3.Error
```

```sql
CREATE TABLE IF NOT EXISTS t (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE,
                              price REAL CHECK (price >= 0), other_id INTEGER REFERENCES other(id));
INSERT INTO t (name, price) VALUES (?, ?);
SELECT col AS alias FROM t WHERE x = ? AND y LIKE 'A%' ORDER BY col DESC LIMIT 10 OFFSET 20;
SELECT cat, COUNT(*), SUM(p), AVG(p), MIN(p), MAX(p) FROM t GROUP BY cat HAVING COUNT(*) > 1;
SELECT a.x, b.y FROM a JOIN b ON b.a_id = a.id;        -- LEFT JOIN keeps all of a
UPDATE t SET price = ? WHERE id = ?;
DELETE FROM t WHERE id = ?;
DROP TABLE IF EXISTS t;
```

---

## 💼 Interview questions

**Q1. What is the difference between a primary key and a foreign key?**
A primary key uniquely identifies each row of its table. A foreign key is a column that refers to the
primary key of another table, creating a relationship between the tables.

**Q2. What is SQL injection and how do you prevent it?**
An attack where user input is put directly into SQL text so it becomes part of the command
(e.g. `' OR '1'='1`). Prevent it with parameterized queries (`?` placeholders), never with string formatting.

**Q3. What is a transaction? What does ACID mean?**
A group of operations that succeed or fail together. ACID = Atomicity (all or nothing), Consistency
(rules are kept), Isolation (transactions don't see each other's half-done work), Durability (committed
data survives crashes).

**Q4. `WHERE` vs `HAVING`?**
`WHERE` filters rows before grouping; `HAVING` filters groups after `GROUP BY` and can use aggregates.

**Q5. `INNER JOIN` vs `LEFT JOIN`?**
`INNER JOIN` keeps only rows that match in both tables. `LEFT JOIN` keeps every row of the left table
and fills `NULL` when there is no match on the right.

**Q6. What does `with conn:` do in sqlite3?**
It starts a transaction: commit on success, rollback on exception. It does not close the connection.

**Q7. When would you choose SQLite and when PostgreSQL/MySQL?**
SQLite: single-user apps, mobile, tests, prototypes, small websites — no server needed. PostgreSQL/MySQL:
many users writing at the same time, big data, network access, advanced features.

**Q8. What is an ORM? Pros and cons?**
A library that maps classes to tables (SQLAlchemy, Django ORM). Pros: less SQL, Python objects, database
independence. Cons: hides what SQL runs, can be slower for complex queries, another thing to learn.

---

## ✅ Checklist before moving on

- [ ] I can explain table, row, column, primary key and foreign key
- [ ] I can create a table with constraints (`NOT NULL`, `UNIQUE`, `CHECK`, `REFERENCES`)
- [ ] I ALWAYS use `?` placeholders and can explain SQL injection
- [ ] I can insert one row and many rows (`executemany`) and get `lastrowid`
- [ ] I can `SELECT` with `WHERE`, `ORDER BY`, `LIMIT`, `LIKE`, `IN`
- [ ] I can use `COUNT/SUM/AVG/MIN/MAX` with `GROUP BY` and `HAVING`
- [ ] I can write an `INNER JOIN` and a `LEFT JOIN`
- [ ] I can `UPDATE` and `DELETE` safely (with `WHERE`) and check `rowcount`
- [ ] I understand `commit`, `rollback` and `with conn:`
- [ ] I use `sqlite3.Row` to get dict-like rows
- [ ] I can write a repository class with CRUD methods

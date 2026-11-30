"""
Day 27 - Databases with SQLite
Run:  python examples.py
Creates a fresh database file `shop.db` next to this file every time it runs
(open it with "DB Browser for SQLite" to look inside).
"""

import sqlite3
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path

DB_PATH = Path(__file__).parent / "shop.db"


def print_rows(title: str, rows) -> None:
    """Small helper to print query results nicely."""
    print(f"-- {title}")
    for row in rows:
        print("  ", tuple(row))


# Start fresh every run
if DB_PATH.exists():
    DB_PATH.unlink()


print("\n=== 1. Connect and cursor ===")
conn = sqlite3.connect(DB_PATH)        # creates shop.db
cur = conn.cursor()
cur.execute("SELECT sqlite_version()")
print("SQLite version:", cur.fetchone()[0])
print("Database file:", DB_PATH.name, "| exists:", DB_PATH.exists())
mem = sqlite3.connect(":memory:")      # a temporary database in RAM
print("In-memory 1+1 =", mem.execute("SELECT 1 + 1").fetchone()[0])
mem.close()


print("\n=== 2. CREATE TABLE with constraints ===")
conn.execute("PRAGMA foreign_keys = ON")   # needed for REFERENCES to be checked
conn.execute("""
    CREATE TABLE customers (
        id    INTEGER PRIMARY KEY AUTOINCREMENT,
        name  TEXT    NOT NULL,
        email TEXT    UNIQUE,
        city  TEXT    DEFAULT 'Unknown'
    )
""")
conn.execute("""
    CREATE TABLE orders (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER NOT NULL REFERENCES customers(id),
        product     TEXT    NOT NULL,
        amount      REAL    CHECK (amount > 0),
        created     TEXT    NOT NULL
    )
""")
tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name").fetchall()
print("Tables:", [t[0] for t in tables if not t[0].startswith("sqlite_")])


print("\n=== 3. INSERT with placeholders ===")
cur = conn.execute(
    "INSERT INTO customers (name, email, city) VALUES (?, ?, ?)",
    ("Ana", "ana@mail.com", "Paris"),
)
print("Inserted Ana with id", cur.lastrowid)
cur = conn.execute(
    "INSERT INTO customers (name, email, city) VALUES (:name, :email, :city)",
    {"name": "Ben", "email": "ben@mail.com", "city": "Berlin"},
)
print("Inserted Ben with id", cur.lastrowid)
more_customers = [
    ("Chen", "chen@mail.com", "Paris"),
    ("Dina", "dina@mail.com", "Rome"),
    ("Eve", None, "Berlin"),
]
conn.executemany("INSERT INTO customers (name, email, city) VALUES (?, ?, ?)", more_customers)
conn.execute("INSERT INTO customers (name) VALUES (?)", ("Finn",))   # city uses DEFAULT
orders = [
    (1, "Laptop", 999.0, "2026-12-01"), (1, "Mouse", 25.0, "2026-12-03"),
    (3, "Desk", 300.0, "2026-12-05"), (2, "Chair", 150.0, "2026-12-05"),
    (2, "Lamp", 40.0, "2026-12-10"), (4, "Laptop", 1100.0, "2026-12-12"),
    (3, "Mouse", 22.5, "2026-12-15"), (1, "Monitor", 210.0, "2026-12-20"),
]
conn.executemany(
    "INSERT INTO orders (customer_id, product, amount, created) VALUES (?, ?, ?, ?)", orders
)
conn.commit()   # SAVE!
print("Customers:", conn.execute("SELECT COUNT(*) FROM customers").fetchone()[0],
      "| Orders:", conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0])


print("\n=== 4. Constraints protect your data ===")
bad_inserts = [
    ("duplicate email", "INSERT INTO customers (name, email) VALUES (?, ?)", ("X", "ana@mail.com")),
    ("missing name", "INSERT INTO customers (email) VALUES (?)", ("x@mail.com",)),
    ("negative amount", "INSERT INTO orders (customer_id, product, amount, created) VALUES (?,?,?,?)",
     (1, "Gift", -5, "2026-12-01")),
    ("unknown customer", "INSERT INTO orders (customer_id, product, amount, created) VALUES (?,?,?,?)",
     (999, "Gift", 5, "2026-12-01")),
]
for label, sql, params in bad_inserts:
    try:
        conn.execute(sql, params)
    except sqlite3.IntegrityError as e:
        print(f"  {label:17} -> IntegrityError: {e}")


print("\n=== 5. SELECT and fetch methods ===")
cur = conn.execute("SELECT id, name, city FROM customers")
print("fetchone :", cur.fetchone())
print("fetchmany:", cur.fetchmany(2))
print("fetchall :", cur.fetchall())
print("Loop over cursor:")
for cid, name, city in conn.execute("SELECT id, name, city FROM customers LIMIT 3"):
    print(f"   #{cid} {name} from {city}")


print("\n=== 6. WHERE, ORDER BY, LIMIT, LIKE, IN, IS NULL ===")
print_rows("customers in Paris",
           conn.execute("SELECT name FROM customers WHERE city = ? ORDER BY name", ("Paris",)))
print_rows("orders >= 200, biggest first",
           conn.execute("SELECT product, amount FROM orders WHERE amount >= ? ORDER BY amount DESC",
                        (200,)))
print_rows("top 3 orders", conn.execute("SELECT product, amount FROM orders ORDER BY amount DESC LIMIT 3"))
print_rows("page 2 (2 per page)", conn.execute("SELECT id, product FROM orders LIMIT 2 OFFSET 2"))
print_rows("names starting with D or E",
           conn.execute("SELECT name FROM customers WHERE name LIKE 'D%' OR name LIKE 'E%'"))
print_rows("city IN (Rome, Berlin)",
           conn.execute("SELECT name, city FROM customers WHERE city IN ('Rome', 'Berlin')"))
print_rows("no email", conn.execute("SELECT name FROM customers WHERE email IS NULL"))
print_rows("DISTINCT cities", conn.execute("SELECT DISTINCT city FROM customers ORDER BY city"))


print("\n=== 7. SQL injection demo (why ? placeholders matter) ===")
evil_input = "nobody' OR '1'='1"
unsafe_sql = f"SELECT name FROM customers WHERE name = '{evil_input}'"
print("Unsafe SQL text:", unsafe_sql)
print("Unsafe result  :", conn.execute(unsafe_sql).fetchall(), "<- leaked EVERY customer!")
safe = conn.execute("SELECT name FROM customers WHERE name = ?", (evil_input,)).fetchall()
print("Safe result    :", safe, "<- input treated as plain text")


print("\n=== 8. Aggregate functions ===")
count, total, avg, low, high = conn.execute(
    "SELECT COUNT(*), SUM(amount), AVG(amount), MIN(amount), MAX(amount) FROM orders"
).fetchone()
print(f"orders={count} total={total} avg={avg:.2f} min={low} max={high}")


print("\n=== 9. GROUP BY and HAVING ===")
print_rows("customers per city",
           conn.execute("SELECT city, COUNT(*) AS n FROM customers GROUP BY city ORDER BY n DESC, city"))
print_rows("sales per product",
           conn.execute("SELECT product, COUNT(*), SUM(amount) FROM orders GROUP BY product "
                        "ORDER BY SUM(amount) DESC"))
print_rows("customers who spent more than 500",
           conn.execute("SELECT customer_id, SUM(amount) AS total FROM orders "
                        "GROUP BY customer_id HAVING total > 500"))


print("\n=== 10. JOIN and LEFT JOIN ===")
print_rows("INNER JOIN: order + customer name", conn.execute("""
    SELECT c.name, o.product, o.amount
    FROM orders o
    JOIN customers c ON o.customer_id = c.id
    ORDER BY c.name, o.amount DESC
"""))
print_rows("LEFT JOIN: total spent by EVERY customer", conn.execute("""
    SELECT c.name, COUNT(o.id) AS n_orders, COALESCE(SUM(o.amount), 0) AS spent
    FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.id
    GROUP BY c.id
    ORDER BY spent DESC
"""))
print_rows("sales per city (JOIN + GROUP BY)", conn.execute("""
    SELECT c.city, ROUND(SUM(o.amount), 2) AS total
    FROM orders o JOIN customers c ON o.customer_id = c.id
    GROUP BY c.city ORDER BY total DESC
"""))


print("\n=== 11. UPDATE and DELETE ===")
cur = conn.execute("UPDATE customers SET city = ? WHERE name = ?", ("Madrid", "Finn"))
print("UPDATE rowcount:", cur.rowcount)
cur = conn.execute("UPDATE orders SET amount = amount * 0.9 WHERE product = ?", ("Laptop",))
print("10% discount on laptops, rows changed:", cur.rowcount)
cur = conn.execute("DELETE FROM orders WHERE amount < ?", (30,))
print("DELETE small orders, rows deleted:", cur.rowcount)
conn.commit()
print_rows("orders now", conn.execute("SELECT id, product, ROUND(amount, 2) FROM orders"))


print("\n=== 12. Transactions: commit and rollback ===")
conn.execute("CREATE TABLE accounts (name TEXT PRIMARY KEY, balance REAL CHECK (balance >= 0))")
conn.executemany("INSERT INTO accounts VALUES (?, ?)", [("Ana", 100.0), ("Ben", 50.0)])
conn.commit()


def transfer(conn: sqlite3.Connection, src: str, dst: str, amount: float) -> None:
    """Move money: both updates happen, or none (thanks to `with conn:`)."""
    with conn:  # commit on success, rollback on exception
        conn.execute("UPDATE accounts SET balance = balance + ? WHERE name = ?", (amount, dst))
        conn.execute("UPDATE accounts SET balance = balance - ? WHERE name = ?", (amount, src))


def balances() -> dict:
    return dict(conn.execute("SELECT name, balance FROM accounts ORDER BY name").fetchall())


transfer(conn, "Ana", "Ben", 30)
print("after transfer 30 :", balances())
try:
    transfer(conn, "Ana", "Ben", 500)   # Ben gets +500 first, then Ana's CHECK fails...
except sqlite3.IntegrityError as e:
    print("transfer 500 failed:", e)
print("after rollback    :", balances(), "<- Ben did NOT keep the 500")

# Manual rollback
conn.execute("DELETE FROM accounts")
print("rows before rollback:", conn.execute("SELECT COUNT(*) FROM accounts").fetchone()[0])
conn.rollback()
print("rows after rollback :", conn.execute("SELECT COUNT(*) FROM accounts").fetchone()[0])


print("\n=== 13. row_factory = sqlite3.Row ===")
conn.row_factory = sqlite3.Row
row = conn.execute("SELECT id, name, city FROM customers WHERE id = ?", (1,)).fetchone()
print("row['name']:", row["name"], "| row[2]:", row[2], "| keys:", row.keys())
print("as dict:", dict(row))
conn.close()


print("\n=== 14. Context managers: with closing(...) + with conn ===")
with closing(sqlite3.connect(DB_PATH)) as conn2:   # closes at the end
    with conn2:                                    # commits at the end
        conn2.execute("INSERT INTO customers (name, city) VALUES (?, ?)", ("Gus", "Oslo"))
    n = conn2.execute("SELECT COUNT(*) FROM customers").fetchone()[0]
    print("customers now:", n)
try:
    conn2.execute("SELECT 1")
except sqlite3.ProgrammingError as e:
    print("After closing():", e)


print("\n=== 15. A repository class (CRUD) ===")


@dataclass
class Book:
    title: str
    author: str
    year: int
    id: int | None = None


class BookRepository:
    """All SQL for books lives here. The rest of the program uses Book objects."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn
        self.conn.row_factory = sqlite3.Row
        with self.conn:
            self.conn.execute("""CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INTEGER)""")

    def add(self, book: Book) -> Book:
        with self.conn:
            cur = self.conn.execute(
                "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
                (book.title, book.author, book.year),
            )
        book.id = cur.lastrowid
        return book

    def get(self, book_id: int) -> Book | None:
        row = self.conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        return Book(**dict(row)) if row else None

    def list_all(self) -> list[Book]:
        return [Book(**dict(r)) for r in self.conn.execute("SELECT * FROM books ORDER BY year")]

    def find_by_author(self, text: str) -> list[Book]:
        rows = self.conn.execute("SELECT * FROM books WHERE author LIKE ?", (f"%{text}%",))
        return [Book(**dict(r)) for r in rows]

    def update(self, book: Book) -> bool:
        with self.conn:
            cur = self.conn.execute(
                "UPDATE books SET title = ?, author = ?, year = ? WHERE id = ?",
                (book.title, book.author, book.year, book.id),
            )
        return cur.rowcount == 1

    def delete(self, book_id: int) -> bool:
        with self.conn:
            cur = self.conn.execute("DELETE FROM books WHERE id = ?", (book_id,))
        return cur.rowcount == 1


with closing(sqlite3.connect(":memory:")) as book_conn:
    repo = BookRepository(book_conn)
    repo.add(Book("Fluent Python", "Luciano Ramalho", 2015))
    repo.add(Book("Automate the Boring Stuff", "Al Sweigart", 2015))
    dune = repo.add(Book("Dune", "Frank Herbert", 1965))
    print("Created:", dune)
    print("Get id 1:", repo.get(1))
    dune.title = "Dune (Deluxe)"
    print("Update ok?", repo.update(dune), "->", repo.get(dune.id).title)
    print("Find 'sweig':", [b.title for b in repo.find_by_author("sweig")])
    print("Delete id 2 ok?", repo.delete(2), "| delete again ok?", repo.delete(2))
    print("All:", [f"{b.year} {b.title}" for b in repo.list_all()])
    print("Missing book:", repo.get(99))


print("\n=== 16. ORMs (SQLAlchemy) - optional ===")
try:
    import sqlalchemy
    print("SQLAlchemy", sqlalchemy.__version__, "is installed. See notes.md section 13.")
except ImportError:
    print("SQLAlchemy is not installed (optional). Install later with: pip install sqlalchemy")

print(f"\nDone! Open {DB_PATH.name} with DB Browser for SQLite to explore the tables.")

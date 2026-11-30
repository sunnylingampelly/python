"""
Day 27 - Solutions: Databases with SQLite
Run:  python solutions.py
Every exercise uses a fresh in-memory database (":memory:"), so no files are created.
Try the exercises yourself first!
"""

import csv
import io
import sqlite3
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Shared sample database (same as in exercises.py)
# ---------------------------------------------------------------------------
def make_school_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript("""
        CREATE TABLE students (
            id INTEGER PRIMARY KEY, name TEXT NOT NULL, city TEXT, age INTEGER);
        CREATE TABLE courses (
            id INTEGER PRIMARY KEY, title TEXT NOT NULL UNIQUE, credits INTEGER);
        CREATE TABLE enrollments (
            student_id INTEGER NOT NULL REFERENCES students(id),
            course_id  INTEGER NOT NULL REFERENCES courses(id),
            score      REAL CHECK (score BETWEEN 0 AND 100),
            PRIMARY KEY (student_id, course_id));
        INSERT INTO students VALUES
            (1, 'Ana', 'Paris', 21), (2, 'Ben', 'Berlin', 23), (3, 'Chen', 'Paris', 20),
            (4, 'Dina', 'Rome', 22), (5, 'Eli', 'Berlin', 25), (6, 'Fay', 'Oslo', 19);
        INSERT INTO courses VALUES (1, 'Python', 5), (2, 'SQL', 3), (3, 'Statistics', 4);
        INSERT INTO enrollments VALUES
            (1, 1, 95), (1, 2, 88), (2, 1, 72), (2, 3, 65), (3, 1, 81),
            (3, 2, 90), (3, 3, 77), (4, 2, 58), (5, 1, 99);
    """)
    conn.commit()
    return conn


# Exercise 1 - CREATE TABLE with constraints.
def create_products_table(conn: sqlite3.Connection) -> None:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id    INTEGER PRIMARY KEY,
            name  TEXT NOT NULL UNIQUE,
            price REAL CHECK (price >= 0),
            stock INTEGER DEFAULT 0
        )
    """)
    conn.commit()


# Exercise 2 - parameterized INSERT, return lastrowid.
def add_product(conn: sqlite3.Connection, name: str, price: float, stock: int = 0) -> int:
    with conn:
        cur = conn.execute(
            "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)", (name, price, stock)
        )
    return cur.lastrowid


# Exercise 3 - fetchone() returns a tuple; take the first item.
def count_students(conn: sqlite3.Connection) -> int:
    return conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]


# Exercise 4 - WHERE + ORDER BY, then flatten the 1-item tuples.
def students_from(conn: sqlite3.Connection, city: str) -> list[str]:
    rows = conn.execute("SELECT name FROM students WHERE city = ? ORDER BY name", (city,))
    return [name for (name,) in rows]


# Exercise 5 - JOIN + GROUP BY + AVG.
def average_per_course(conn: sqlite3.Connection) -> dict[str, float]:
    rows = conn.execute("""
        SELECT c.title, ROUND(AVG(e.score), 1)
        FROM enrollments e JOIN courses c ON c.id = e.course_id
        GROUP BY c.id
        ORDER BY c.title
    """)
    return dict(rows.fetchall())


# Exercise 6 - JOIN filtered by one student, best score first.
def student_report(conn: sqlite3.Connection, student_id: int) -> list[tuple[str, float]]:
    return conn.execute("""
        SELECT c.title, e.score
        FROM enrollments e JOIN courses c ON c.id = e.course_id
        WHERE e.student_id = ?
        ORDER BY e.score DESC
    """, (student_id,)).fetchall()


# Exercise 7 - LEFT JOIN keeps students with no enrollment (course_id is NULL).
def not_enrolled(conn: sqlite3.Connection) -> list[str]:
    rows = conn.execute("""
        SELECT s.name
        FROM students s LEFT JOIN enrollments e ON e.student_id = s.id
        WHERE e.student_id IS NULL
        ORDER BY s.name
    """)
    return [r[0] for r in rows]


# Exercise 8 - LIKE with a placeholder: the % signs go in the VALUE, not the SQL.
def search_students(conn: sqlite3.Connection, text: str) -> list[str]:
    rows = conn.execute(
        "SELECT name FROM students WHERE name LIKE ? ORDER BY name", (f"%{text}%",)
    )
    return [r[0] for r in rows]


# Exercise 9 - validate in Python first, then UPDATE and check rowcount.
def update_score(conn: sqlite3.Connection, student_id: int, course_id: int, score: float) -> bool:
    if not 0 <= score <= 100:
        raise ValueError(f"score must be between 0 and 100, got {score}")
    with conn:
        cur = conn.execute(
            "UPDATE enrollments SET score = ? WHERE student_id = ? AND course_id = ?",
            (score, student_id, course_id),
        )
    return cur.rowcount == 1


# Exercise 10 - `with conn:` rolls back ALL inserts if one fails.
def enroll_many(conn: sqlite3.Connection, student_id: int, course_ids: list[int]) -> bool:
    try:
        with conn:
            for course_id in course_ids:
                conn.execute(
                    "INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)",
                    (student_id, course_id),
                )
        return True
    except sqlite3.IntegrityError:
        return False


# Exercise 11 - repository class with CRUD for a dataclass.
@dataclass
class Task:
    title: str
    done: bool = False
    id: int | None = None


class TaskRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn
        self.conn.row_factory = sqlite3.Row
        with self.conn:
            self.conn.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)""")

    @staticmethod
    def _to_task(row: sqlite3.Row) -> Task:
        return Task(title=row["title"], done=bool(row["done"]), id=row["id"])  # 0/1 -> bool

    def add(self, title: str) -> Task:
        if not title.strip():
            raise ValueError("title cannot be empty")
        with self.conn:
            cur = self.conn.execute("INSERT INTO tasks (title) VALUES (?)", (title.strip(),))
        return Task(title.strip(), False, cur.lastrowid)

    def get(self, task_id: int) -> Task | None:
        row = self.conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        return self._to_task(row) if row else None

    def list(self, done: bool | None = None) -> list[Task]:
        if done is None:
            rows = self.conn.execute("SELECT * FROM tasks ORDER BY id")
        else:
            rows = self.conn.execute("SELECT * FROM tasks WHERE done = ? ORDER BY id", (int(done),))
        return [self._to_task(r) for r in rows]

    def mark_done(self, task_id: int) -> bool:
        with self.conn:
            cur = self.conn.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
        return cur.rowcount == 1

    def delete(self, task_id: int) -> bool:
        with self.conn:
            cur = self.conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        return cur.rowcount == 1


# Exercise 12 - CSV -> table -> SQL report.
SALES_CSV = """date,region,product,units,price
2026-11-03,North,Pen,10,1.5
2026-11-15,South,Notebook,5,4.0
2026-11-20,North,Notebook,3,4.0
2026-12-01,East,Pen,20,1.5
2026-12-05,South,Bag,2,25.0
2026-12-09,North,Bag,1,25.0
2026-12-18,East,Notebook,8,4.0
"""


def import_sales(conn: sqlite3.Connection, csv_text: str) -> int:
    conn.execute("""CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY, date TEXT, region TEXT, product TEXT, units INTEGER, price REAL)""")
    reader = csv.DictReader(io.StringIO(csv_text))
    rows = [(r["date"], r["region"], r["product"], int(r["units"]), float(r["price"])) for r in reader]
    with conn:
        conn.executemany(
            "INSERT INTO sales (date, region, product, units, price) VALUES (?, ?, ?, ?, ?)", rows
        )
    return len(rows)


def sales_report(conn: sqlite3.Connection) -> dict:
    by_region = conn.execute("""
        SELECT region, ROUND(SUM(units * price), 2) AS revenue
        FROM sales GROUP BY region ORDER BY revenue DESC""").fetchall()
    best = conn.execute("""
        SELECT product FROM sales GROUP BY product
        ORDER BY SUM(units * price) DESC LIMIT 1""").fetchone()
    by_month = conn.execute("""
        SELECT substr(date, 1, 7) AS month, ROUND(SUM(units * price), 2)
        FROM sales GROUP BY month ORDER BY month""").fetchall()
    return {
        "by_region": dict(by_region),
        "best_product": best[0] if best else None,
        "by_month": dict(by_month),
    }


def show(label, func, *args):
    try:
        print(f"{label}: {func(*args)!r}")
    except Exception as e:
        print(f"{label}: ERROR -> {type(e).__name__}: {e}")


if __name__ == "__main__":
    # Ex1 + Ex2
    conn = sqlite3.connect(":memory:")
    show("Ex1 ", create_products_table, conn)
    show("Ex1 columns", lambda: [r[1] for r in conn.execute("PRAGMA table_info(products)")])
    show("Ex2 ", lambda: [add_product(conn, "Pen", 1.5, 100), add_product(conn, "Cup", 6.0)])
    show("Ex2 bad price", add_product, conn, "Broken", -1.0)
    conn.close()

    db = make_school_db()
    show("Ex3 ", count_students, db)
    show("Ex4 ", students_from, db, "Paris")
    show("Ex5 ", average_per_course, db)
    show("Ex6 ", student_report, db, 3)
    show("Ex7 ", not_enrolled, db)
    show("Ex8a", search_students, db, "e")
    show("Ex8b", search_students, db, "x' OR '1'='1")
    show("Ex9a", update_score, db, 4, 2, 75)
    show("Ex9b", update_score, db, 4, 3, 75)
    show("Ex9c", update_score, db, 4, 2, 120)
    show("Ex10a", enroll_many, db, 6, [1, 2])
    show("Ex10b", enroll_many, db, 4, [1, 99])     # course 99 does not exist
    show("Ex10 Dina's courses", lambda: db.execute(
        "SELECT COUNT(*) FROM enrollments WHERE student_id = 4").fetchone()[0])
    db.close()

    tconn = sqlite3.connect(":memory:")
    repo = TaskRepository(tconn)
    show("Ex11 add", lambda: [repo.add("Learn SQL"), repo.add("Write tests"), repo.add("Sleep")])
    show("Ex11 done?", repo.mark_done, 2)
    show("Ex11 open", lambda: [t.title for t in (repo.list(done=False) or [])])
    show("Ex11 get", repo.get, 2)
    show("Ex11 delete", lambda: (repo.delete(1), repo.delete(1)))
    show("Ex11 all", lambda: [t.id for t in (repo.list() or [])])
    tconn.close()

    sconn = sqlite3.connect(":memory:")
    show("Ex12 import", import_sales, sconn, SALES_CSV)
    show("Ex12 report", sales_report, sconn)
    sconn.close()

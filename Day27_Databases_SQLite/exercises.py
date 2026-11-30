"""
Day 27 - Exercises: Databases with SQLite
Write your code inside each function (replace `pass`).
Run:  python exercises.py
The file runs without errors even before you solve anything (results show None).
Every exercise uses an in-memory database (":memory:"), so no files are created.
ALWAYS use ? placeholders. Solutions: solutions.py
"""

import csv
import io
import sqlite3
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Sample database used by exercises 3-10 (already complete - read it!)
#   students(id, name, city, age)
#   courses(id, title, credits)
#   enrollments(student_id -> students.id, course_id -> courses.id, score)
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


# ---------------------------------------------------------------------------
# Exercise 1 (Easy) - Create a table
# Create table `products` with columns:
#   id INTEGER PRIMARY KEY, name TEXT (required and unique),
#   price REAL (must be >= 0), stock INTEGER (default 0)
# Expected columns: ['id', 'name', 'price', 'stock']
# ---------------------------------------------------------------------------
def create_products_table(conn: sqlite3.Connection) -> None:
    pass


# ---------------------------------------------------------------------------
# Exercise 2 (Easy) - Insert and return the new id
#   [add_product(conn, "Pen", 1.5, 100), add_product(conn, "Cup", 6.0)] -> [1, 2]
#   add_product(conn, "Broken", -1.0) -> IntegrityError: CHECK constraint failed: price >= 0
# Remember to commit (or use `with conn:`).
# ---------------------------------------------------------------------------
def add_product(conn: sqlite3.Connection, name: str, price: float, stock: int = 0) -> int:
    pass


# ---------------------------------------------------------------------------
# Exercise 3 (Easy) - Count rows
#   count_students(db) -> 6
# ---------------------------------------------------------------------------
def count_students(conn: sqlite3.Connection) -> int:
    pass


# ---------------------------------------------------------------------------
# Exercise 4 (Easy) - WHERE + ORDER BY
# Return the names of students from `city`, sorted A-Z, as a list of strings.
#   students_from(db, "Paris") -> ['Ana', 'Chen']
# ---------------------------------------------------------------------------
def students_from(conn: sqlite3.Connection, city: str) -> list[str]:
    pass


# ---------------------------------------------------------------------------
# Exercise 5 (Medium) - JOIN + GROUP BY + AVG
# Return {course_title: average_score} rounded to 1 decimal, sorted by title.
#   Expected: {'Python': 86.8, 'SQL': 78.7, 'Statistics': 71.0}
# ---------------------------------------------------------------------------
def average_per_course(conn: sqlite3.Connection) -> dict[str, float]:
    pass


# ---------------------------------------------------------------------------
# Exercise 6 (Medium) - Report card
# Return [(course_title, score), ...] for one student, best score first.
#   student_report(db, 3) -> [('SQL', 90.0), ('Python', 81.0), ('Statistics', 77.0)]
# ---------------------------------------------------------------------------
def student_report(conn: sqlite3.Connection, student_id: int) -> list[tuple[str, float]]:
    pass


# ---------------------------------------------------------------------------
# Exercise 7 (Medium) - LEFT JOIN
# Return the names of students who are NOT enrolled in any course.
#   not_enrolled(db) -> ['Fay']
# ---------------------------------------------------------------------------
def not_enrolled(conn: sqlite3.Connection) -> list[str]:
    pass


# ---------------------------------------------------------------------------
# Exercise 8 (Medium) - Safe search
# Return names (sorted) that CONTAIN `text` (use LIKE with a ? placeholder).
# It must be safe against SQL injection.
#   search_students(db, "e")              -> ['Ben', 'Chen', 'Eli']   (LIKE ignores case)
#   search_students(db, "x' OR '1'='1")   -> []
# ---------------------------------------------------------------------------
def search_students(conn: sqlite3.Connection, text: str) -> list[str]:
    pass


# ---------------------------------------------------------------------------
# Exercise 9 (Medium) - UPDATE with validation
# Change the score of one enrollment. Raise ValueError if the score is not
# between 0 and 100. Return True if a row was changed, False if that
# enrollment does not exist.
#   update_score(db, 4, 2, 75)   -> True
#   update_score(db, 4, 3, 75)   -> False   (Dina is not in Statistics)
#   update_score(db, 4, 2, 120)  -> ValueError: score must be between 0 and 100, got 120
# ---------------------------------------------------------------------------
def update_score(conn: sqlite3.Connection, student_id: int, course_id: int, score: float) -> bool:
    pass


# ---------------------------------------------------------------------------
# Exercise 10 (Medium) - All or nothing (transaction)
# Enroll a student in several courses. If ANY insert fails (IntegrityError,
# e.g. the course does not exist), NONE of them must be saved; return False.
# Otherwise return True.
#   enroll_many(db, 6, [1, 2])   -> True
#   enroll_many(db, 4, [1, 99])  -> False  and Dina still has only 1 course
# ---------------------------------------------------------------------------
def enroll_many(conn: sqlite3.Connection, student_id: int, course_ids: list[int]) -> bool:
    pass


# ---------------------------------------------------------------------------
# Exercise 11 (Hard) - A repository class
# Complete TaskRepository (table: tasks(id, title, done)). Store done as 0/1
# but return Task objects with a real bool. Methods:
#   add(title) -> Task          (ValueError if title is empty/blank)
#   get(task_id) -> Task | None
#   list(done=None) -> list[Task]   (None = all, True/False = filter), ordered by id
#   mark_done(task_id) -> bool
#   delete(task_id) -> bool
# Expected:
#   add x3      -> [Task(title='Learn SQL', done=False, id=1), Task(title='Write tests', ...id=2), ...id=3)]
#   mark_done(2)-> True
#   open tasks  -> ['Learn SQL', 'Sleep']
#   get(2)      -> Task(title='Write tests', done=True, id=2)
#   delete(1) twice -> (True, False)
#   all ids     -> [2, 3]
# ---------------------------------------------------------------------------
@dataclass
class Task:
    title: str
    done: bool = False
    id: int | None = None


class TaskRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn
        # create the table here

    def add(self, title: str) -> Task:
        pass

    def get(self, task_id: int) -> Task | None:
        pass

    def list(self, done: bool | None = None) -> list[Task]:
        pass

    def mark_done(self, task_id: int) -> bool:
        pass

    def delete(self, task_id: int) -> bool:
        pass


# ---------------------------------------------------------------------------
# Exercise 12 (Hard, mini-challenge) - CSV to SQL report
# a) import_sales(conn, csv_text): create table `sales` and insert every CSV row
#    (convert units to int and price to float). Return the number of rows.
#    -> 7
# b) sales_report(conn): use SQL (not Python loops!) to return
#    {"by_region": {region: revenue} sorted by revenue DESC,
#     "best_product": product with the largest revenue,
#     "by_month": {"YYYY-MM": revenue} sorted by month}
#    revenue = units * price.   Hint: substr(date, 1, 7) gives "2026-11".
#    Expected:
#    {'by_region': {'South': 70.0, 'East': 62.0, 'North': 52.0}, 'best_product': 'Bag',
#     'by_month': {'2026-11': 47.0, '2026-12': 137.0}}
# ---------------------------------------------------------------------------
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
    pass


def sales_report(conn: sqlite3.Connection) -> dict:
    pass


# ---------------------------------------------------------------------------
# Test runner - do not change.
# ---------------------------------------------------------------------------
def show(label, func, *args):
    try:
        print(f"{label}: {func(*args)!r}")
    except Exception as e:
        print(f"{label}: ERROR -> {type(e).__name__}: {e}")


if __name__ == "__main__":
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

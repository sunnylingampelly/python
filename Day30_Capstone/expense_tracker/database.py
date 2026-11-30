"""
database.py - the ONLY file that knows about SQL (the "repository" pattern).

Concepts used: sqlite3, parameterized queries, transactions (Day 27),
context managers (Day 22), generators (Day 23), pathlib (Day 16).
"""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from datetime import date
from pathlib import Path

from models import Category, Expense, NotFoundError

SCHEMA = """
CREATE TABLE IF NOT EXISTS expenses (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    amount      REAL    NOT NULL CHECK (amount > 0),
    category    TEXT    NOT NULL,
    description TEXT    NOT NULL,
    spent_on    TEXT    NOT NULL              -- ISO date 'YYYY-MM-DD'
);
CREATE INDEX IF NOT EXISTS idx_expenses_date ON expenses (spent_on);

CREATE TABLE IF NOT EXISTS budgets (
    category      TEXT PRIMARY KEY,
    monthly_limit REAL NOT NULL CHECK (monthly_limit > 0)
);
"""


class ExpenseRepository:
    """CRUD for expenses and budgets. Use ':memory:' for tests."""

    def __init__(self, db_path: str | Path = ":memory:") -> None:
        self.db_path = str(db_path)
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        with self.conn:
            self.conn.executescript(SCHEMA)

    # --- context manager: `with ExpenseRepository(path) as repo:` -----------
    def __enter__(self) -> ExpenseRepository:
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()

    def close(self) -> None:
        self.conn.close()

    # --- helpers --------------------------------------------------------------
    @staticmethod
    def _to_expense(row: sqlite3.Row) -> Expense:
        return Expense(
            amount=row["amount"],
            category=Category(row["category"]),
            description=row["description"],
            spent_on=date.fromisoformat(row["spent_on"]),
            id=row["id"],
        )

    # --- Create ---------------------------------------------------------------
    def add(self, expense: Expense) -> Expense:
        with self.conn:
            cur = self.conn.execute(
                "INSERT INTO expenses (amount, category, description, spent_on) VALUES (?, ?, ?, ?)",
                (expense.amount, expense.category.value, expense.description,
                 expense.spent_on.isoformat()),
            )
        expense.id = cur.lastrowid
        return expense

    # --- Read -----------------------------------------------------------------
    def get(self, expense_id: int) -> Expense:
        row = self.conn.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,)).fetchone()
        if row is None:
            raise NotFoundError(f"No expense with id {expense_id}.")
        return self._to_expense(row)

    def iter_expenses(
        self,
        start: date | None = None,
        end: date | None = None,
        category: Category | None = None,
        newest_first: bool = True,
    ) -> Iterator[Expense]:
        """Generator: yields expenses one by one (memory friendly for big tables)."""
        sql = "SELECT * FROM expenses WHERE 1 = 1"
        params: list = []
        if start is not None:
            sql += " AND spent_on >= ?"
            params.append(start.isoformat())
        if end is not None:
            sql += " AND spent_on <= ?"
            params.append(end.isoformat())
        if category is not None:
            sql += " AND category = ?"
            params.append(category.value)
        sql += " ORDER BY spent_on DESC, id DESC" if newest_first else " ORDER BY spent_on, id"
        for row in self.conn.execute(sql, params):
            yield self._to_expense(row)

    def search(self, text: str) -> list[Expense]:
        rows = self.conn.execute(
            "SELECT * FROM expenses WHERE description LIKE ? ORDER BY spent_on DESC, id DESC",
            (f"%{text.strip()}%",),
        )
        return [self._to_expense(r) for r in rows]

    def count(self) -> int:
        return self.conn.execute("SELECT COUNT(*) FROM expenses").fetchone()[0]

    def totals_by_category(self, start: date, end: date) -> dict[Category, float]:
        """SQL does the grouping (GROUP BY) - fast even with many rows."""
        rows = self.conn.execute(
            """SELECT category, ROUND(SUM(amount), 2) AS total
               FROM expenses WHERE spent_on BETWEEN ? AND ?
               GROUP BY category ORDER BY total DESC""",
            (start.isoformat(), end.isoformat()),
        )
        return {Category(r["category"]): r["total"] for r in rows}

    # --- Update ---------------------------------------------------------------
    def update(self, expense: Expense) -> Expense:
        if expense.id is None:
            raise NotFoundError("Cannot update an expense without an id.")
        with self.conn:
            cur = self.conn.execute(
                """UPDATE expenses SET amount = ?, category = ?, description = ?, spent_on = ?
                   WHERE id = ?""",
                (expense.amount, expense.category.value, expense.description,
                 expense.spent_on.isoformat(), expense.id),
            )
        if cur.rowcount == 0:
            raise NotFoundError(f"No expense with id {expense.id}.")
        return expense

    # --- Delete ---------------------------------------------------------------
    def delete(self, expense_id: int) -> None:
        with self.conn:
            cur = self.conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        if cur.rowcount == 0:
            raise NotFoundError(f"No expense with id {expense_id}.")

    # --- Budgets --------------------------------------------------------------
    def set_budget(self, category: Category, monthly_limit: float) -> None:
        with self.conn:
            self.conn.execute(
                """INSERT INTO budgets (category, monthly_limit) VALUES (?, ?)
                   ON CONFLICT(category) DO UPDATE SET monthly_limit = excluded.monthly_limit""",
                (category.value, monthly_limit),
            )

    def remove_budget(self, category: Category) -> None:
        with self.conn:
            self.conn.execute("DELETE FROM budgets WHERE category = ?", (category.value,))

    def get_budgets(self) -> dict[Category, float]:
        rows = self.conn.execute("SELECT category, monthly_limit FROM budgets ORDER BY category")
        return {Category(r["category"]): r["monthly_limit"] for r in rows}

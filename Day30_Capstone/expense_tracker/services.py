"""
services.py - the business logic ("the brain"). No SQL and no input()/print() here,
so everything is easy to test.

Concepts used: OOP (Day 18-20), dataclasses + properties, decorators (Day 22),
generators / itertools / collections (Day 10, 23), datetime (Day 25).
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterator
from dataclasses import dataclass
from datetime import date
from itertools import islice

from database import ExpenseRepository
from models import Category, Expense, ValidationError, parse_month
from utils import month_bounds, timed

WARNING_LEVEL = 0.8   # warn when 80% of a budget is used


@dataclass(frozen=True)
class BudgetStatus:
    category: Category
    limit: float
    spent: float

    @property
    def fraction(self) -> float:
        return self.spent / self.limit if self.limit else 0.0

    @property
    def remaining(self) -> float:
        return round(self.limit - self.spent, 2)

    @property
    def level(self) -> str:
        """'ok', 'warning' (>= 80%) or 'over' (> 100%)."""
        if self.fraction > 1:
            return "over"
        if self.fraction >= WARNING_LEVEL:
            return "warning"
        return "ok"


class ExpenseService:
    def __init__(self, repo: ExpenseRepository) -> None:
        self.repo = repo

    # ----- adding / changing ---------------------------------------------------
    @timed
    def add_expense(
        self,
        amount: float | str,
        category: Category | str,
        description: str,
        spent_on: date | str | None = None,
    ) -> tuple[Expense, list[str]]:
        """Validate, save, and return (expense, budget alerts caused by it)."""
        expense = Expense(
            amount=amount,
            category=category,
            description=description,
            spent_on=spent_on if spent_on is not None else date.today(),
        )
        if expense.spent_on > date.today():
            raise ValidationError("The date cannot be in the future.")
        self.repo.add(expense)
        alerts = [a for a in self.budget_alerts(expense.month) if expense.category.value in a]
        return expense, alerts

    def update_expense(self, expense_id: int, **changes) -> Expense:
        """Change some fields, e.g. update_expense(3, amount=9.5)."""
        current = self.repo.get(expense_id)
        data = current.to_dict() | changes
        updated = Expense(
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            spent_on=data.get("spent_on", data["date"]),
            id=expense_id,
        )
        return self.repo.update(updated)

    def delete_expense(self, expense_id: int) -> None:
        self.repo.delete(expense_id)

    def set_budget(self, category: Category | str, monthly_limit: float | str) -> None:
        cat = category if isinstance(category, Category) else Category.from_text(category)
        try:
            limit = round(float(monthly_limit), 2)
        except (TypeError, ValueError):
            raise ValidationError(f"Budget must be a number, got {monthly_limit!r}.") from None
        if limit <= 0:
            raise ValidationError("Budget must be greater than 0.")
        self.repo.set_budget(cat, limit)

    # ----- reading ------------------------------------------------------------
    def recent(self, limit: int = 10, category: Category | str | None = None) -> list[Expense]:
        cat = Category.from_text(category) if isinstance(category, str) else category
        return list(islice(self.repo.iter_expenses(category=cat), limit))   # generator + islice

    def search(self, text: str) -> list[Expense]:
        if not text.strip():
            raise ValidationError("Search text cannot be empty.")
        return self.repo.search(text)

    def expenses_in_month(self, month: str) -> Iterator[Expense]:
        start, end = month_bounds(*parse_month(month))
        return self.repo.iter_expenses(start=start, end=end, newest_first=False)

    # ----- calculations -------------------------------------------------------
    @timed
    def total_for_month(self, month: str) -> float:
        return round(sum(e.amount for e in self.expenses_in_month(month)), 2)

    @timed
    def totals_by_category(self, month: str) -> dict[Category, float]:
        start, end = month_bounds(*parse_month(month))
        return self.repo.totals_by_category(start, end)

    def monthly_totals(self, year: int) -> dict[str, float]:
        """{'2026-01': 0.0, ..., '2026-12': 512.3} - every month of the year."""
        totals: dict[str, float] = defaultdict(float)
        for e in self.repo.iter_expenses(start=date(year, 1, 1), end=date(year, 12, 31)):
            totals[e.month] += e.amount
        return {f"{year}-{m:02d}": round(totals[f"{year}-{m:02d}"], 2) for m in range(1, 13)}

    def daily_average(self, month: str) -> float:
        year, mon = parse_month(month)
        start, end = month_bounds(year, mon)
        today = date.today()
        if start > today:
            return 0.0
        days = (min(end, today) - start).days + 1      # don't count future days
        return round(self.total_for_month(month) / days, 2)

    def top_expenses(self, month: str, n: int = 3) -> list[Expense]:
        return sorted(self.expenses_in_month(month), key=lambda e: e.amount, reverse=True)[:n]

    def budget_status(self, month: str) -> list[BudgetStatus]:
        spent = self.totals_by_category(month)
        return [
            BudgetStatus(category=cat, limit=limit, spent=spent.get(cat, 0.0))
            for cat, limit in self.repo.get_budgets().items()
        ]

    def budget_alerts(self, month: str) -> list[str]:
        alerts = []
        for status in self.budget_status(month):
            if status.level == "over":
                alerts.append(f"OVER BUDGET: {status.category.value} is at {status.fraction:.0%} "
                              f"({status.spent:.2f} of {status.limit:.2f})")
            elif status.level == "warning":
                alerts.append(f"Warning: {status.category.value} is at {status.fraction:.0%} "
                              f"of its budget ({status.remaining:.2f} left)")
        return alerts

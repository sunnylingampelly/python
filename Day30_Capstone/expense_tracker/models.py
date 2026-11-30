"""
models.py - the data of the app (no database, no printing here).

Concepts used: Enum (StrEnum), dataclasses, __post_init__ validation,
custom exceptions (Day 17), type hints (Day 24), classmethods (Day 20).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import StrEnum


# ---------------------------------------------------------------------------
# Custom exceptions - one base class so callers can catch "any app error"
# ---------------------------------------------------------------------------
class ExpenseError(Exception):
    """Base class for all errors of this app."""


class ValidationError(ExpenseError):
    """The user gave invalid data (negative amount, unknown category...)."""


class NotFoundError(ExpenseError):
    """No expense with that id."""


# ---------------------------------------------------------------------------
# Category - a fixed set of choices
# ---------------------------------------------------------------------------
class Category(StrEnum):
    FOOD = "food"
    TRANSPORT = "transport"
    HOUSING = "housing"
    BILLS = "bills"
    HEALTH = "health"
    ENTERTAINMENT = "entertainment"
    SHOPPING = "shopping"
    OTHER = "other"

    @classmethod
    def from_text(cls, text: str) -> Category:
        """Accept 'food', 'FOOD', ' Food ' or a unique prefix like 'tra'."""
        cleaned = text.strip().lower()
        if not cleaned:
            raise ValidationError("Category cannot be empty.")
        try:
            return cls(cleaned)
        except ValueError:
            pass
        matches = [c for c in cls if c.value.startswith(cleaned)]
        if len(matches) == 1:
            return matches[0]
        raise ValidationError(
            f"Unknown category '{text}'. Choose one of: {', '.join(cls.choices())}"
        )

    @classmethod
    def choices(cls) -> list[str]:
        return [c.value for c in cls]


# ---------------------------------------------------------------------------
# Expense - one row of spending
# ---------------------------------------------------------------------------
MAX_DESCRIPTION = 100


@dataclass
class Expense:
    amount: float
    category: Category
    description: str
    spent_on: date = field(default_factory=date.today)
    id: int | None = None

    def __post_init__(self) -> None:
        # amount: must be a positive number, stored with 2 decimals
        try:
            self.amount = round(float(self.amount), 2)
        except (TypeError, ValueError):
            raise ValidationError(f"Amount must be a number, got {self.amount!r}.") from None
        if self.amount <= 0:
            raise ValidationError("Amount must be greater than 0.")
        if self.amount > 1_000_000:
            raise ValidationError("Amount is unrealistically large (max 1,000,000).")

        # category: accept text and convert it
        if not isinstance(self.category, Category):
            self.category = Category.from_text(str(self.category))

        # description: required, trimmed, limited length
        self.description = str(self.description).strip()
        if not self.description:
            raise ValidationError("Description cannot be empty.")
        if len(self.description) > MAX_DESCRIPTION:
            raise ValidationError(f"Description is too long (max {MAX_DESCRIPTION} characters).")

        # date: accept 'YYYY-MM-DD' text too
        if isinstance(self.spent_on, str):
            self.spent_on = parse_date(self.spent_on)

    @property
    def month(self) -> str:
        """'YYYY-MM' - handy for grouping."""
        return self.spent_on.strftime("%Y-%m")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "date": self.spent_on.isoformat(),
            "category": self.category.value,
            "amount": self.amount,
            "description": self.description,
        }

    def __str__(self) -> str:
        ident = f"#{self.id:<4}" if self.id is not None else "#new "
        return (f"{ident} {self.spent_on.isoformat()}  {self.category.value:<13} "
                f"{self.amount:>9.2f}  {self.description}")


def parse_date(text: str) -> date:
    """Turn 'YYYY-MM-DD' (or 'today') into a date, with a friendly error."""
    cleaned = text.strip().lower()
    if cleaned in ("", "today"):
        return date.today()
    try:
        return date.fromisoformat(cleaned)
    except ValueError:
        raise ValidationError(f"Invalid date '{text}'. Use the format YYYY-MM-DD.") from None


def parse_month(text: str) -> tuple[int, int]:
    """Turn 'YYYY-MM' into (year, month)."""
    try:
        year_s, month_s = text.strip().split("-")
        year, month = int(year_s), int(month_s)
        if not 1 <= month <= 12 or not 1900 <= year <= 2999:
            raise ValueError
        return year, month
    except ValueError:
        raise ValidationError(f"Invalid month '{text}'. Use the format YYYY-MM.") from None

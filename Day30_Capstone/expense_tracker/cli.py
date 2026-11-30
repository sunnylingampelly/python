"""
cli.py - the interactive, menu-driven interface.

All input goes through ONE function (self.input), so tests or scripts can replace it.
Concepts used: classes (Day 18), exceptions (Day 17), dict dispatch (Day 10),
match statement (Day 5), input validation loops (Day 6).
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from models import Category, ExpenseError, ValidationError, parse_date, parse_month
from reports import export_csv, save_category_chart, text_report
from services import ExpenseService
from utils import current_month

EXPORT_DIR = Path(__file__).parent / "exports"


class QuitMenu(Exception):
    """Raised to leave the menu (user typed 0, or input ended)."""


class ExpenseCLI:
    def __init__(self, service: ExpenseService, input_func: Callable[[str], str] = input) -> None:
        self.service = service
        self._input = input_func
        self.actions: dict[str, tuple[str, Callable[[], None]]] = {
            "1": ("Add an expense", self.add),
            "2": ("Show recent expenses", self.show_recent),
            "3": ("Search expenses", self.search),
            "4": ("Edit an expense", self.edit),
            "5": ("Delete an expense", self.delete),
            "6": ("Set a monthly budget", self.set_budget),
            "7": ("Monthly report", self.report),
            "8": ("Export a month to CSV", self.export),
            "9": ("Save a chart (needs matplotlib)", self.chart),
            "0": ("Exit", self.quit),
        }

    # ----- input helpers ------------------------------------------------------
    def input(self, prompt: str) -> str:
        try:
            # lstrip("﻿"): PowerShell may add an invisible BOM character to piped input
            return self._input(prompt).lstrip("﻿").strip()
        except (EOFError, KeyboardInterrupt):     # Ctrl+Z / Ctrl+C / end of piped input
            print()
            raise QuitMenu from None

    def ask(self, prompt: str, convert: Callable[[str], object], default: str | None = None,
            attempts: int = 3):
        """Ask until `convert(text)` works. Empty answer -> default (if given)."""
        suffix = f" [{default}]" if default is not None else ""
        for _ in range(attempts):
            text = self.input(f"{prompt}{suffix}: ")
            if not text and default is not None:
                text = default
            try:
                return convert(text)
            except (ValueError, ExpenseError) as e:
                print(f"  ! {e}")
        raise ValidationError("Too many invalid answers - back to the menu.")

    @staticmethod
    def _positive_float(text: str) -> float:
        try:
            value = float(text.replace(",", "."))    # accept 12,50 as well
        except ValueError:
            raise ValueError(f"'{text}' is not a number. Example: 12.50") from None
        if value <= 0:
            raise ValueError("Please enter a number greater than 0.")
        return value

    @staticmethod
    def _positive_int(text: str) -> int:
        try:
            value = int(text)
        except ValueError:
            raise ValueError(f"'{text}' is not a whole number. Example: 3") from None
        if value <= 0:
            raise ValueError("Please enter a whole number greater than 0.")
        return value

    @staticmethod
    def _non_empty(text: str) -> str:
        if not text:
            raise ValueError("This field cannot be empty.")
        return text

    @staticmethod
    def _month(text: str) -> str:
        parse_month(text)          # raises ValidationError if wrong
        return text

    # ----- main loop ----------------------------------------------------------
    def run(self) -> None:
        print("\nWelcome to the Personal Expense Tracker!")
        while True:
            print("\n----------- MENU -----------")
            for key, (label, _) in self.actions.items():
                print(f"  {key}. {label}")
            try:
                choice = self.input("Choose an option: ")
                if choice not in self.actions:
                    print(f"  ! '{choice}' is not a valid option. Type a number from 0 to 9.")
                    continue
                self.actions[choice][1]()
            except QuitMenu:
                print("Goodbye! Your data is saved.")
                return
            except ExpenseError as e:              # our own errors: show, keep running
                print(f"  ! {e}")

    # ----- actions ------------------------------------------------------------
    def quit(self) -> None:
        raise QuitMenu

    def add(self) -> None:
        amount = self.ask("Amount", self._positive_float)
        print("  Categories:", ", ".join(Category.choices()))
        category = self.ask("Category", Category.from_text)
        description = self.ask("Description", self._non_empty)
        spent_on = self.ask("Date YYYY-MM-DD", parse_date, default="today")
        expense, alerts = self.service.add_expense(amount, category, description, spent_on)
        print(f"  Saved: {expense}")
        for alert in alerts:
            print(f"  ! {alert}")

    def show_recent(self) -> None:
        limit = self.ask("How many", self._positive_int, default="10")
        expenses = self.service.recent(limit)
        if not expenses:
            print("  No expenses yet. Choose 1 to add one.")
            return
        print("  ID    DATE        CATEGORY         AMOUNT  DESCRIPTION")
        for e in expenses:
            print("  " + str(e))

    def search(self) -> None:
        text = self.input("Text to search: ")
        results = self.service.search(text)
        print(f"  {len(results)} result(s)")
        for e in results:
            print("  " + str(e))

    def edit(self) -> None:
        expense_id = self.ask("Expense id", self._positive_int)
        current = self.service.repo.get(expense_id)
        print(f"  Editing: {current}   (press Enter to keep a value)")
        amount = self.ask("Amount", self._positive_float, default=str(current.amount))
        category = self.ask("Category", Category.from_text, default=current.category.value)
        description = self.input(f"Description [{current.description}]: ") or current.description
        updated = self.service.update_expense(
            expense_id, amount=amount, category=category, description=description
        )
        print(f"  Updated: {updated}")

    def delete(self) -> None:
        expense_id = self.ask("Expense id", self._positive_int)
        expense = self.service.repo.get(expense_id)
        if self.input(f"Delete '{expense.description}' ({expense.amount:.2f})? y/n: ").lower() == "y":
            self.service.delete_expense(expense_id)
            print("  Deleted.")
        else:
            print("  Cancelled.")

    def set_budget(self) -> None:
        category = self.ask("Category", Category.from_text)
        limit = self.ask("Monthly limit", self._positive_float)
        self.service.set_budget(category, limit)
        print(f"  Budget for {category.value} set to {limit:.2f} per month.")

    def report(self) -> None:
        month = self.ask("Month YYYY-MM", self._month, default=current_month())
        print(text_report(self.service, month))

    def export(self) -> None:
        month = self.ask("Month YYYY-MM", self._month, default=current_month())
        path = EXPORT_DIR / f"expenses_{month}.csv"
        n = export_csv(self.service.expenses_in_month(month), path)
        print(f"  Exported {n} expense(s) to {path}")

    def chart(self) -> None:
        month = self.ask("Month YYYY-MM", self._month, default=current_month())
        totals = self.service.totals_by_category(month)
        path = save_category_chart(totals, EXPORT_DIR / f"chart_{month}.png", f"Spending {month}")
        if path is None:
            print("  No chart: matplotlib is not installed (pip install matplotlib) or no data.")
        else:
            print(f"  Chart saved to {path}")

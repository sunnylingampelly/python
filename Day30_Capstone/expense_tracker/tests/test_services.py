"""
Unit tests for the expense tracker (Day 24: unittest).

Run from the expense_tracker folder:
    python -m unittest discover -s tests -v
Every test uses a fresh in-memory database, so no files are touched.
"""

import contextlib
import csv
import io
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

# Make the app modules importable even when this file is run directly
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cli import ExpenseCLI  # noqa: E402
from database import ExpenseRepository  # noqa: E402
from models import Category, Expense, NotFoundError, ValidationError, parse_month  # noqa: E402
from reports import export_csv, text_report  # noqa: E402
from services import BudgetStatus, ExpenseService  # noqa: E402
from utils import month_bounds, progress_bar, timed  # noqa: E402

D1 = date(2025, 11, 5)
D2 = date(2025, 11, 20)
D3 = date(2025, 12, 3)


class ModelTests(unittest.TestCase):
    def test_category_from_text_accepts_case_spaces_and_prefix(self):
        self.assertIs(Category.from_text(" FOOD "), Category.FOOD)
        self.assertIs(Category.from_text("tra"), Category.TRANSPORT)

    def test_category_unknown_raises(self):
        with self.assertRaises(ValidationError):
            Category.from_text("pizza")

    def test_expense_validation(self):
        e = Expense("12.345", "food", "  lunch  ", "2026-12-01")
        self.assertEqual(e.amount, 12.35)            # rounded to 2 decimals
        self.assertEqual(e.description, "lunch")     # trimmed
        self.assertEqual(e.spent_on, date(2026, 12, 1))
        self.assertEqual(e.month, "2026-12")
        for bad in (0, -5, "abc"):
            with self.subTest(amount=bad), self.assertRaises(ValidationError):
                Expense(bad, "food", "x")
        with self.assertRaises(ValidationError):
            Expense(5, "food", "   ")
        with self.assertRaises(ValidationError):
            Expense(5, "food", "x", "31/12/2026")

    def test_parse_month(self):
        self.assertEqual(parse_month("2026-02"), (2026, 2))
        with self.assertRaises(ValidationError):
            parse_month("2026-13")


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        self.repo = ExpenseRepository(":memory:")

    def tearDown(self):
        self.repo.close()

    def test_crud(self):
        e = self.repo.add(Expense(10, "food", "pizza", D1))
        self.assertIsNotNone(e.id)
        self.assertEqual(self.repo.get(e.id).description, "pizza")
        e.amount = 11
        self.repo.update(e)
        self.assertEqual(self.repo.get(e.id).amount, 11)
        self.repo.delete(e.id)
        with self.assertRaises(NotFoundError):
            self.repo.get(e.id)
        with self.assertRaises(NotFoundError):
            self.repo.delete(e.id)

    def test_iter_expenses_is_a_generator_with_filters(self):
        self.repo.add(Expense(1, "food", "a", D1))
        self.repo.add(Expense(2, "transport", "b", D2))
        self.repo.add(Expense(3, "food", "c", D3))
        gen = self.repo.iter_expenses(category=Category.FOOD)
        self.assertTrue(hasattr(gen, "__next__"))
        self.assertEqual([e.description for e in gen], ["c", "a"])   # newest first
        november = list(self.repo.iter_expenses(start=D1, end=date(2025, 11, 30)))
        self.assertEqual(len(november), 2)

    def test_sql_injection_is_harmless(self):
        self.repo.add(Expense(1, "food", "normal", D1))
        self.assertEqual(self.repo.search("x' OR '1'='1"), [])
        self.assertEqual(self.repo.count(), 1)


class ServiceTests(unittest.TestCase):
    def setUp(self):
        self.repo = ExpenseRepository(":memory:")
        self.service = ExpenseService(self.repo)
        self.service.add_expense(20, "food", "Supermarket", D1)
        self.service.add_expense(5.5, "food", "Coffee beans", D2)
        self.service.add_expense(30, "transport", "Train ticket", D2)
        self.service.add_expense(100, "bills", "Internet", D3)

    def tearDown(self):
        self.repo.close()

    def test_totals(self):
        self.assertEqual(self.service.total_for_month("2025-11"), 55.5)
        self.assertEqual(
            self.service.totals_by_category("2025-11"),
            {Category.TRANSPORT: 30.0, Category.FOOD: 25.5},
        )
        totals = self.service.monthly_totals(2025)
        self.assertEqual(len(totals), 12)
        self.assertEqual(totals["2025-11"], 55.5)
        self.assertEqual(totals["2025-12"], 100.0)
        self.assertEqual(totals["2025-01"], 0.0)

    def test_future_date_rejected(self):
        with self.assertRaises(ValidationError):
            self.service.add_expense(5, "food", "time travel", date.today() + timedelta(days=1))

    def test_search_and_recent(self):
        self.assertEqual([e.description for e in self.service.search("coffee")], ["Coffee beans"])
        with self.assertRaises(ValidationError):
            self.service.search("  ")
        self.assertEqual(len(self.service.recent(2)), 2)
        self.assertEqual(self.service.recent(10, "transport")[0].description, "Train ticket")

    def test_top_expenses(self):
        top = self.service.top_expenses("2025-11", 2)
        self.assertEqual([e.amount for e in top], [30.0, 20.0])

    def test_update_expense(self):
        first = self.service.recent(10)[-1]           # the oldest one: Supermarket
        updated = self.service.update_expense(first.id, amount=22, description="Big shop")
        self.assertEqual((updated.amount, updated.description), (22.0, "Big shop"))
        self.assertEqual(self.repo.get(first.id).category, Category.FOOD)

    def test_budget_levels_and_alerts(self):
        self.service.set_budget("food", 30)        # 25.5 / 30 = 85% -> warning
        self.service.set_budget("transport", 25)   # 30 / 25 = 120% -> over
        self.service.set_budget("bills", 500)      # 0 in November -> ok
        levels = {s.category: s.level for s in self.service.budget_status("2025-11")}
        self.assertEqual(levels, {Category.FOOD: "warning", Category.TRANSPORT: "over",
                                  Category.BILLS: "ok"})
        alerts = self.service.budget_alerts("2025-11")
        self.assertEqual(len(alerts), 2)
        self.assertTrue(any(a.startswith("OVER BUDGET: transport") for a in alerts))

    def test_add_returns_alert_for_its_category(self):
        self.service.set_budget("food", 30)
        _, alerts = self.service.add_expense(10, "food", "More food", D2)   # 35.5 / 30
        self.assertEqual(len(alerts), 1)
        self.assertIn("food", alerts[0])

    def test_invalid_budget(self):
        for bad in (0, -1, "lots"):
            with self.subTest(limit=bad), self.assertRaises(ValidationError):
                self.service.set_budget("food", bad)

    def test_budget_status_properties(self):
        s = BudgetStatus(Category.FOOD, limit=200, spent=50)
        self.assertEqual((s.fraction, s.remaining, s.level), (0.25, 150.0, "ok"))


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.repo = ExpenseRepository(":memory:")
        self.service = ExpenseService(self.repo)
        self.service.add_expense(20, "food", "Supermarket", D1)
        self.service.add_expense(30, "transport", "Train", D2)

    def tearDown(self):
        self.repo.close()

    def test_export_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sub" / "out.csv"
            n = export_csv(self.service.expenses_in_month("2025-11"), path)
            self.assertEqual(n, 2)
            with open(path, newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
        self.assertEqual(rows[0]["description"], "Supermarket")
        self.assertEqual(rows[1]["amount"], "30.0")

    def test_text_report(self):
        report = text_report(self.service, "2025-11")
        self.assertIn("EXPENSE REPORT  2025-11", report)
        self.assertIn("50.00", report)
        self.assertIn("transport", report)
        self.assertIn("(no expenses this month)", text_report(self.service, "2024-01"))


class UtilsAndCliTests(unittest.TestCase):
    def test_month_bounds_and_progress_bar(self):
        self.assertEqual(month_bounds(2028, 2), (date(2028, 2, 1), date(2028, 2, 29)))
        self.assertEqual(progress_bar(0.5, 10), "[#####-----]")
        self.assertEqual(progress_bar(3, 4), "[####]")

    def test_timed_keeps_name_and_result(self):
        @timed
        def double(x):
            """doc"""
            return x * 2
        self.assertEqual(double(4), 8)
        self.assertEqual(double.__name__, "double")

    def test_cli_with_fake_input_survives_bad_answers(self):
        repo = ExpenseRepository(":memory:")
        answers = iter(["7x", "1", "-3", "12.5", "pizza", "food", "Lunch", "", "0"])
        cli = ExpenseCLI(ExpenseService(repo), input_func=lambda prompt: next(answers))
        with contextlib.redirect_stdout(io.StringIO()) as out:   # hide the menu output
            cli.run()                              # must not raise
        self.assertIn("not a valid option", out.getvalue())
        self.assertEqual(repo.count(), 1)
        self.assertEqual(repo.get(1).amount, 12.5)
        repo.close()

    def test_cli_stops_cleanly_at_end_of_input(self):
        repo = ExpenseRepository(":memory:")

        def no_more_input(prompt):
            raise EOFError

        with contextlib.redirect_stdout(io.StringIO()):
            ExpenseCLI(ExpenseService(repo), input_func=no_more_input).run()   # must not raise
        repo.close()


if __name__ == "__main__":
    unittest.main()

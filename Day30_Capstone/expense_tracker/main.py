"""
main.py - the entry point.

    python main.py                       -> interactive menu
    python main.py add 12.5 food "lunch" -> quick add (optional --date YYYY-MM-DD)
    python main.py list --limit 5        -> recent expenses (optional --category food)
    python main.py report                -> report for this month (optional --month YYYY-MM)
    python main.py budget food 300       -> set a monthly budget
    python main.py search coffee         -> search descriptions
    python main.py delete 3              -> delete expense #3
    python main.py export out.csv        -> export a month to CSV (optional --month)
    python main.py demo                  -> add sample data to play with
    python main.py --help                -> help for everything

Global options: --db PATH (use another database file), --verbose (show timings).
Concepts used: argparse, sys.exit codes, if __name__ == "__main__" (Day 15).
"""

from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from pathlib import Path

from cli import ExpenseCLI
from database import ExpenseRepository
from models import Category, ExpenseError
from reports import export_csv, text_report
from services import ExpenseService
from utils import current_month, setup_logging

DEFAULT_DB = Path(__file__).parent / "expenses.db"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Personal Expense Tracker - track spending, budgets and reports.",
    )
    parser.add_argument("--db", default=str(DEFAULT_DB), help="database file (default: expenses.db)")
    parser.add_argument("-v", "--verbose", action="store_true", help="show debug/timing messages")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("add", help="add an expense")
    p.add_argument("amount", type=float, help="e.g. 12.5")
    p.add_argument("category", help=f"one of: {', '.join(Category.choices())}")
    p.add_argument("description", help='e.g. "lunch with Ana" (use quotes for spaces)')
    p.add_argument("--date", default=None, help="YYYY-MM-DD (default: today)")

    p = sub.add_parser("list", help="show recent expenses")
    p.add_argument("--limit", type=int, default=10)
    p.add_argument("--category", default=None)

    p = sub.add_parser("report", help="monthly report")
    p.add_argument("--month", default=current_month(), help="YYYY-MM (default: this month)")

    p = sub.add_parser("budget", help="set a monthly budget for a category")
    p.add_argument("category")
    p.add_argument("limit", type=float)

    p = sub.add_parser("search", help="search descriptions")
    p.add_argument("text")

    p = sub.add_parser("delete", help="delete an expense by id")
    p.add_argument("id", type=int)

    p = sub.add_parser("export", help="export one month to CSV")
    p.add_argument("path", help="output file, e.g. december.csv")
    p.add_argument("--month", default=current_month())

    sub.add_parser("demo", help="add sample data")
    sub.add_parser("menu", help="interactive menu (same as no command)")
    return parser


def add_demo_data(service: ExpenseService) -> int:
    today = date.today()
    samples = [
        (0, 12.50, "food", "Lunch at the cafe"), (1, 45.00, "transport", "Monthly bus pass"),
        (2, 64.30, "food", "Supermarket"), (3, 9.99, "entertainment", "Streaming subscription"),
        (4, 120.00, "bills", "Electricity bill"), (5, 3.20, "food", "Coffee"),
        (6, 35.00, "health", "Pharmacy"), (8, 89.90, "shopping", "Running shoes"),
        (10, 18.00, "entertainment", "Cinema tickets"), (12, 22.40, "food", "Pizza night"),
        (31, 700.00, "housing", "Rent"), (33, 58.10, "food", "Supermarket"),
        (36, 15.00, "transport", "Taxi"),
    ]
    for days_ago, amount, cat, desc in samples:
        service.add_expense(amount, cat, desc, today - timedelta(days=days_ago))
    service.set_budget("food", 150)
    service.set_budget("entertainment", 30)
    return len(samples)


def run_command(args: argparse.Namespace, service: ExpenseService) -> int:
    """Run one command. Returns an exit code (0 = success)."""
    match args.command:
        case "add":
            expense, alerts = service.add_expense(args.amount, args.category, args.description,
                                                  args.date)
            print(f"Saved: {expense}")
            for alert in alerts:
                print(f"! {alert}")
        case "list":
            expenses = service.recent(args.limit, args.category)
            if not expenses:
                print("No expenses found.")
            for e in expenses:
                print(e)
        case "report":
            print(text_report(service, args.month))
        case "budget":
            service.set_budget(args.category, args.limit)
            print(f"Budget for {args.category} set to {args.limit:.2f}.")
        case "search":
            results = service.search(args.text)
            print(f"{len(results)} result(s)")
            for e in results:
                print(e)
        case "delete":
            service.delete_expense(args.id)
            print(f"Deleted expense #{args.id}.")
        case "export":
            n = export_csv(service.expenses_in_month(args.month), args.path)
            print(f"Exported {n} expense(s) to {Path(args.path).resolve()}")
        case "demo":
            print(f"Added {add_demo_data(service)} sample expenses and 2 budgets. "
                  f"Try: python main.py report")
        case "menu" | None:
            ExpenseCLI(service).run()
    return 0


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    setup_logging(args.verbose)
    try:
        with ExpenseRepository(args.db) as repo:   # closes the database at the end
            return run_command(args, ExpenseService(repo))
    except ExpenseError as e:                     # our validation / not-found errors
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

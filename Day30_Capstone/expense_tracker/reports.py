"""
reports.py - turn data into something people can read: text, CSV, a chart.

Concepts used: csv + pathlib (Day 16), f-string formatting (Day 4),
optional third-party import (Day 15/28), generators as input (Day 23).
"""

from __future__ import annotations

import csv
from collections.abc import Iterable
from pathlib import Path

from models import Category, Expense
from services import ExpenseService
from utils import progress_bar

CSV_FIELDS = ["id", "date", "category", "amount", "description"]


def export_csv(expenses: Iterable[Expense], path: str | Path) -> int:
    """Write expenses to a CSV file. Accepts any iterable (list or generator). Returns rows written."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for expense in expenses:
            writer.writerow(expense.to_dict())
            count += 1
    return count


def text_report(service: ExpenseService, month: str) -> str:
    """A monthly report as one multi-line string (easy to print, save or test)."""
    total = service.total_for_month(month)
    by_category = service.totals_by_category(month)
    lines = [
        "=" * 56,
        f"  EXPENSE REPORT  {month}",
        "=" * 56,
        f"  Total spent   : {total:>10.2f}",
        f"  Daily average : {service.daily_average(month):>10.2f}",
        "",
        "  By category:",
    ]
    if not by_category:
        lines.append("    (no expenses this month)")
    for cat, amount in by_category.items():
        share = amount / total if total else 0
        lines.append(f"    {cat.value:<13} {amount:>9.2f}  {share:>4.0%} {progress_bar(share, 15)}")

    statuses = service.budget_status(month)
    if statuses:
        lines += ["", "  Budgets:"]
        for s in statuses:
            flag = {"ok": "ok", "warning": "WARNING", "over": "OVER!"}[s.level]
            lines.append(f"    {s.category.value:<13} {s.spent:>8.2f} / {s.limit:<8.2f} "
                         f"{progress_bar(s.fraction, 15)} {flag}")

    top = service.top_expenses(month, 3)
    if top:
        lines += ["", "  Biggest expenses:"]
        lines += [f"    {e.spent_on}  {e.amount:>8.2f}  {e.description}" for e in top]

    alerts = service.budget_alerts(month)
    if alerts:
        lines += ["", "  Alerts:"] + [f"    ! {a}" for a in alerts]
    lines.append("=" * 56)
    return "\n".join(lines)


def save_category_chart(totals: dict[Category, float], path: str | Path, title: str = "") -> Path | None:
    """Save a bar chart with matplotlib if it is installed. Returns the path or None."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return None
    if not totals:
        return None
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    names = [c.value for c in totals]
    values = list(totals.values())
    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(names, values, color="tab:blue")
    ax.bar_label(bars, fmt="%.0f", padding=2)
    ax.set_title(title or "Spending by category")
    ax.set_ylabel("Amount")
    ax.tick_params(axis="x", rotation=20)
    fig.tight_layout()
    fig.savefig(path, dpi=100)
    plt.close(fig)
    return path

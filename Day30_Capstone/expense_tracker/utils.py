"""
utils.py - small helpers shared by the other modules.

Concepts used: decorators with functools.wraps (Day 22), logging (Day 17),
time.perf_counter (Day 29), calendar/datetime (Day 25).
"""

from __future__ import annotations

import calendar
import functools
import logging
import time
from collections.abc import Callable
from datetime import date
from typing import ParamSpec, TypeVar

logger = logging.getLogger("expense_tracker")

P = ParamSpec("P")
R = TypeVar("R")


def setup_logging(verbose: bool = False) -> None:
    """Show DEBUG messages (timings) only when --verbose is used."""
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )


def timed(func: Callable[P, R]) -> Callable[P, R]:
    """Decorator: log how long a function took (visible with --verbose)."""

    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000
            logger.debug("%s took %.2f ms", func.__qualname__, elapsed_ms)

    return wrapper


def month_bounds(year: int, month: int) -> tuple[date, date]:
    """First and last day of a month, e.g. (2026-02-01, 2026-02-28)."""
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, 1), date(year, month, last_day)


def current_month() -> str:
    return date.today().strftime("%Y-%m")


def progress_bar(fraction: float, width: int = 20) -> str:
    """Text bar like [##########----------] (ASCII only, safe for the Windows console)."""
    fraction = max(0.0, fraction)
    filled = min(width, round(fraction * width))
    return "[" + "#" * filled + "-" * (width - filled) + "]"

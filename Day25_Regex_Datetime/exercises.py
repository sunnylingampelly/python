"""
Day 25 - Exercises: Regular expressions and datetime
Write your code inside each function (replace `pass`).
Run:  python exercises.py
The file runs without errors even before you solve anything (results show None).
Compare your output with the "Expected" comments. Solutions: solutions.py
"""

import re
from datetime import date, datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
except ImportError:
    ZoneInfo = None


# ---------------------------------------------------------------------------
# Exercise 1 (Easy) - Find all numbers
# Return a list of all whole numbers in the text, as ints.
#   find_numbers("I have 3 cats, 12 fish and 100 ants")
#   Expected: [3, 12, 100]
# ---------------------------------------------------------------------------
def find_numbers(text: str) -> list[int]:
    pass


# ---------------------------------------------------------------------------
# Exercise 2 (Easy) - Validate a username
# Valid username: 3 to 16 characters, only letters, digits or "_",
# and it must START with a letter. Use re.fullmatch.
#   is_valid_username("ana_99")  -> True
#   is_valid_username("9lives")  -> False   (starts with digit)
#   is_valid_username("ab")      -> False   (too short)
#   is_valid_username("bad-name")-> False   (dash not allowed)
# ---------------------------------------------------------------------------
def is_valid_username(name: str) -> bool:
    pass


# ---------------------------------------------------------------------------
# Exercise 3 (Easy) - Pretty date
# Return the date in the form "Friday, 25 December 2026" using strftime.
#   pretty_date(date(2026, 12, 25))  -> "Friday, 25 December 2026"
# ---------------------------------------------------------------------------
def pretty_date(d: date) -> str:
    pass


# ---------------------------------------------------------------------------
# Exercise 4 (Easy) - Days between two ISO dates
#   days_between("2026-12-25", "2027-01-01") -> 7
#   days_between("2027-01-01", "2026-12-25") -> 7   (always positive)
# ---------------------------------------------------------------------------
def days_between(first: str, second: str) -> int:
    pass


# ---------------------------------------------------------------------------
# Exercise 5 (Medium) - Extract emails
# Return all email addresses from the text, lowercased, without duplicates,
# in the order they first appear.
#   text = "Write to Ana@Example.com, bob@mail.org or ana@example.com."
#   Expected: ['ana@example.com', 'bob@mail.org']
# ---------------------------------------------------------------------------
def extract_emails(text: str) -> list[str]:
    pass


# ---------------------------------------------------------------------------
# Exercise 6 (Medium) - Mask card numbers
# Card numbers look like "1234 5678 9012 3456" or "1234-5678-9012-3456".
# Replace the first 12 digits with "*" but keep the separators and last 4 digits.
#   mask_cards("Paid with 1234 5678 9012 3456 today")
#   Expected: "Paid with **** **** **** 3456 today"
#   mask_cards("Card: 1111-2222-3333-4444")
#   Expected: "Card: ****-****-****-4444"
# Hint: use groups for the separators and the last 4 digits.
# ---------------------------------------------------------------------------
def mask_cards(text: str) -> str:
    pass


# ---------------------------------------------------------------------------
# Exercise 7 (Medium) - Convert date format in text
# Change every DD/MM/YYYY date in the text into YYYY-MM-DD using re.sub
# with backreferences.
#   convert_dates("Start 25/12/2026, end 01/01/2027.")
#   Expected: "Start 2026-12-25, end 2027-01-01."
# ---------------------------------------------------------------------------
def convert_dates(text: str) -> str:
    pass


# ---------------------------------------------------------------------------
# Exercise 8 (Medium) - Age calculator
# Return the age in full years. Both arguments are ISO strings.
#   age("2000-12-31", "2026-12-25") -> 25
#   age("2000-12-25", "2026-12-25") -> 26   (birthday today!)
#   age("2008-02-29", "2026-02-28") -> 17
# ---------------------------------------------------------------------------
def age(birth_iso: str, today_iso: str) -> int:
    pass


# ---------------------------------------------------------------------------
# Exercise 9 (Medium) - Parse a duration
# Turn a text like "1h 30m 15s" into a timedelta. Any part may be missing,
# and the order is always h, m, s.
#   parse_duration("1h 30m 15s") -> 1:30:15
#   parse_duration("45m")        -> 0:45:00
#   parse_duration("2h 5s")      -> 2:00:05
# Hint: one pattern with three optional named groups, or findall on (\d+)([hms]).
# ---------------------------------------------------------------------------
def parse_duration(text: str) -> timedelta:
    pass


# ---------------------------------------------------------------------------
# Exercise 10 (Medium) - World meeting planner
# Given a meeting time in UTC and a list of time zone names, return a dict
# {zone_name: "HH:MM (Day)"} with the local time in each zone.
#   meeting = datetime(2026, 12, 25, 15, 0, tzinfo=timezone.utc)
#   meeting_times(meeting, ["Europe/London", "Asia/Tokyo", "America/Los_Angeles"])
#   Expected: {'Europe/London': '15:00 (Fri)', 'Asia/Tokyo': '00:00 (Sat)',
#              'America/Los_Angeles': '07:00 (Fri)'}
# ---------------------------------------------------------------------------
def meeting_times(meeting_utc: datetime, zones: list[str]) -> dict[str, str]:
    pass


# ---------------------------------------------------------------------------
# Exercise 11 (Hard) - Log analyser
# Each log line looks like:
#   "2026-12-25 10:00:01 INFO GET /home 200 120ms"
#   <date> <time> <LEVEL> <METHOD> <path> <status> <duration>ms
# Return a dict with:
#   "levels":    count of each level, e.g. {"INFO": 3, "ERROR": 2}
#   "slowest":   the path with the largest duration
#   "avg_ms":    average duration (rounded to 1 decimal)
#   "errors_at": list of times (HH:MM:SS) of lines with status >= 500
#   "span":      timedelta between first and last line
# Ignore lines that do not match the pattern.
# Expected for SAMPLE_LOG below:
#   {'levels': {'INFO': 3, 'ERROR': 2, 'WARNING': 1}, 'slowest': '/report',
#    'avg_ms': 1083.3, 'errors_at': ['10:02:15', '10:30:00'],
#    'span': datetime.timedelta(seconds=1800)}   (= 30 minutes)
# ---------------------------------------------------------------------------
SAMPLE_LOG = """2026-12-25 10:00:00 INFO GET /home 200 120ms
2026-12-25 10:01:30 INFO GET /about 200 80ms
2026-12-25 10:02:15 ERROR POST /login 500 900ms
this line is garbage and must be ignored
2026-12-25 10:10:00 WARNING GET /report 200 4100ms
2026-12-25 10:20:00 INFO GET /home 200 100ms
2026-12-25 10:30:00 ERROR GET /api/data 503 1200ms"""


def analyse_log(log_text: str) -> dict:
    pass


# ---------------------------------------------------------------------------
# Exercise 12 (Hard, mini-challenge) - Working days countdown
# Count the WORKING days (Monday-Friday) from `start` (inclusive) to `end`
# (exclusive), skipping any dates in `holidays`.
# Also write `next_working_day(d, holidays)` that returns the first working
# day AFTER d.
#   holidays = {date(2026, 12, 25), date(2026, 12, 28), date(2027, 1, 1)}
#   working_days(date(2026, 12, 21), date(2027, 1, 4), holidays) -> 7
#   next_working_day(date(2026, 12, 24), holidays) -> datetime.date(2026, 12, 29)
# ---------------------------------------------------------------------------
def working_days(start: date, end: date, holidays: set[date]) -> int:
    pass


def next_working_day(d: date, holidays: set[date]) -> date:
    pass


# ---------------------------------------------------------------------------
# Test runner - do not change. It just prints your results.
# ---------------------------------------------------------------------------
def show(label, func, *args):
    try:
        print(f"{label}: {func(*args)!r}")
    except Exception as e:  # keep running even if a solution is broken
        print(f"{label}: ERROR -> {type(e).__name__}: {e}")


if __name__ == "__main__":
    show("Ex1 ", find_numbers, "I have 3 cats, 12 fish and 100 ants")
    show("Ex2 ", lambda: [is_valid_username(n) for n in ["ana_99", "9lives", "ab", "bad-name"]])
    show("Ex3 ", pretty_date, date(2026, 12, 25))
    show("Ex4 ", days_between, "2026-12-25", "2027-01-01")
    show("Ex5 ", extract_emails, "Write to Ana@Example.com, bob@mail.org or ana@example.com.")
    show("Ex6a", mask_cards, "Paid with 1234 5678 9012 3456 today")
    show("Ex6b", mask_cards, "Card: 1111-2222-3333-4444")
    show("Ex7 ", convert_dates, "Start 25/12/2026, end 01/01/2027.")
    show("Ex8 ", lambda: [age("2000-12-31", "2026-12-25"), age("2000-12-25", "2026-12-25"),
                          age("2008-02-29", "2026-02-28")])
    show("Ex9 ", lambda: [str(parse_duration(s)) for s in ["1h 30m 15s", "45m", "2h 5s"]])
    show("Ex10", meeting_times, datetime(2026, 12, 25, 15, 0, tzinfo=timezone.utc),
         ["Europe/London", "Asia/Tokyo", "America/Los_Angeles"])
    show("Ex11", analyse_log, SAMPLE_LOG)
    hol = {date(2026, 12, 25), date(2026, 12, 28), date(2027, 1, 1)}
    show("Ex12a", working_days, date(2026, 12, 21), date(2027, 1, 4), hol)
    show("Ex12b", next_working_day, date(2026, 12, 24), hol)

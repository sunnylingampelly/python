"""
Day 25 - Solutions: Regular expressions and datetime
Run:  python solutions.py
Try the exercises yourself first!
"""

import re
from datetime import date, datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
except ImportError:
    ZoneInfo = None
    ZoneInfoNotFoundError = Exception


# Exercise 1 - \d+ finds runs of digits; convert each to int.
def find_numbers(text: str) -> list[int]:
    return [int(n) for n in re.findall(r"\d+", text)]


# Exercise 2 - fullmatch makes sure the WHOLE name follows the rule.
# [A-Za-z] = first char is a letter, \w{2,15} = 2..15 more word chars -> total 3..16
def is_valid_username(name: str) -> bool:
    return re.fullmatch(r"[A-Za-z]\w{2,15}", name) is not None


# Exercise 3 - %A weekday, %d day, %B month name, %Y year.
def pretty_date(d: date) -> str:
    return d.strftime("%A, %d %B %Y")


# Exercise 4 - subtracting dates gives a timedelta; abs() keeps it positive.
def days_between(first: str, second: str) -> int:
    d1 = date.fromisoformat(first)
    d2 = date.fromisoformat(second)
    return abs((d2 - d1).days)


# Exercise 5 - findall, then remove duplicates while keeping order
# (dict.fromkeys keeps insertion order).
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def extract_emails(text: str) -> list[str]:
    found = [e.lower() for e in EMAIL.findall(text)]
    return list(dict.fromkeys(found))


# Exercise 6 - capture the separators (group 1..3) and the last 4 digits (group 4).
CARD = re.compile(r"\b\d{4}([ -])\d{4}([ -])\d{4}([ -])(\d{4})\b")


def mask_cards(text: str) -> str:
    return CARD.sub(r"****\1****\2****\3\4", text)


# Exercise 7 - groups for day, month, year, then reorder them with \3-\2-\1.
def convert_dates(text: str) -> str:
    return re.sub(r"\b(\d{2})/(\d{2})/(\d{4})\b", r"\3-\2-\1", text)


# Exercise 8 - compare (month, day) tuples to know if the birthday has happened.
def age(birth_iso: str, today_iso: str) -> int:
    birth = date.fromisoformat(birth_iso)
    today = date.fromisoformat(today_iso)
    years = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        years -= 1
    return years


# Exercise 9 - findall returns pairs like ('1', 'h'); map the unit to a keyword.
def parse_duration(text: str) -> timedelta:
    units = {"h": "hours", "m": "minutes", "s": "seconds"}
    parts = {units[unit]: int(value) for value, unit in re.findall(r"(\d+)\s*([hms])", text)}
    return timedelta(**parts)


# Exercise 10 - astimezone() converts an aware datetime into another zone.
def meeting_times(meeting_utc: datetime, zones: list[str]) -> dict[str, str]:
    result = {}
    for zone in zones:
        try:
            local = meeting_utc.astimezone(ZoneInfo(zone))
            result[zone] = local.strftime("%H:%M (%a)")
        except (ZoneInfoNotFoundError, TypeError):
            result[zone] = "unknown zone (pip install tzdata on Windows)"
    return result


# Exercise 11 - one compiled pattern with named groups, then simple counting.
SAMPLE_LOG = """2026-12-25 10:00:00 INFO GET /home 200 120ms
2026-12-25 10:01:30 INFO GET /about 200 80ms
2026-12-25 10:02:15 ERROR POST /login 500 900ms
this line is garbage and must be ignored
2026-12-25 10:10:00 WARNING GET /report 200 4100ms
2026-12-25 10:20:00 INFO GET /home 200 100ms
2026-12-25 10:30:00 ERROR GET /api/data 503 1200ms"""

LOG_LINE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<level>[A-Z]+) (?P<method>[A-Z]+) (?P<path>\S+) "
    r"(?P<status>\d{3}) (?P<ms>\d+)ms$",
    re.M,
)


def analyse_log(log_text: str) -> dict:
    levels: dict[str, int] = {}
    durations: list[tuple[int, str]] = []   # (ms, path)
    errors_at: list[str] = []
    stamps: list[datetime] = []

    for m in LOG_LINE.finditer(log_text):
        levels[m["level"]] = levels.get(m["level"], 0) + 1
        durations.append((int(m["ms"]), m["path"]))
        if int(m["status"]) >= 500:
            errors_at.append(m["time"])
        stamps.append(datetime.fromisoformat(f"{m['date']} {m['time']}"))

    if not durations:
        return {}
    return {
        "levels": levels,
        "slowest": max(durations)[1],
        "avg_ms": round(sum(ms for ms, _ in durations) / len(durations), 1),
        "errors_at": errors_at,
        "span": max(stamps) - min(stamps),
    }


# Exercise 12 - walk day by day; weekday() < 5 means Monday..Friday.
def is_working_day(d: date, holidays: set[date]) -> bool:
    return d.weekday() < 5 and d not in holidays


def working_days(start: date, end: date, holidays: set[date]) -> int:
    count = 0
    current = start
    while current < end:
        if is_working_day(current, holidays):
            count += 1
        current += timedelta(days=1)
    return count


def next_working_day(d: date, holidays: set[date]) -> date:
    d += timedelta(days=1)
    while not is_working_day(d, holidays):
        d += timedelta(days=1)
    return d


def show(label, func, *args):
    try:
        print(f"{label}: {func(*args)!r}")
    except Exception as e:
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

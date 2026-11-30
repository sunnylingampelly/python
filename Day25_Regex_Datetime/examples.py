"""
Day 25 - Regular expressions and datetime
Run:  python examples.py
Every section prints its results so you can compare them with notes.md.
"""

import calendar
import re
import time
from datetime import date, datetime, time as dtime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
except ImportError:  # very old Python only
    ZoneInfo = None
    ZoneInfoNotFoundError = Exception


# ---------------------------------------------------------------------------
# PART 1 - REGULAR EXPRESSIONS
# ---------------------------------------------------------------------------

print("\n=== 1. Raw strings ===")
print("normal string length of '\\n':", len("\n"))    # 1 character (newline)
print("raw string length of r'\\n':", len(r"\n"))     # 2 characters: \ and n
print("Pattern without r:", repr("\bcat\b"))          # contains backspace characters!
print("Pattern with r:   ", repr(r"\bcat\b"))


print("\n=== 2. match / search / fullmatch ===")
text = "Order 66 shipped on 2026-12-25, order 7 on 2026-12-31."
print("search :", re.search(r"\d+", text))       # first number anywhere
print("match  :", re.match(r"\d+", text))        # None: text does not START with a digit
print("match  :", re.match(r"Order", text))
print("fullmatch('2026'):", re.fullmatch(r"\d+", "2026"))
print("fullmatch('20x6'):", re.fullmatch(r"\d+", "20x6"))

m = re.search(r"\d+", "abc 123 def")
if m:  # always check for None
    print("group:", m.group(), "| start:", m.start(), "| end:", m.end(), "| span:", m.span())

# Walrus operator: assign and test in one line
if (m := re.search(r"room (\d+)", "Meet in room 42")):
    print("Room number:", m.group(1))


print("\n=== 3. findall / finditer ===")
print("findall:", re.findall(r"\d+", text))
for m in re.finditer(r"\d{4}-\d{2}-\d{2}", text):
    print(f"  found date {m.group()} at position {m.start()}-{m.end()}")


print("\n=== 4. sub and split ===")
print(re.sub(r"\d", "#", "Card 1234-5678"))                # replace every digit
print(re.sub(r"\s+", " ", "too    many     spaces   "))   # normalise spaces
print(re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "3 apples, 10 pears"))
print(re.split(r"[,;]\s*", "red, green;blue,  yellow"))
print(re.split(r"\s*\|\s*", "a | b|c  |  d"))              # | must be escaped


print("\n=== 5. Metacharacters ===")
words = ["cat", "cut", "c9t", "ct", "coat"]
print("c.t matches:", [w for w in words if re.fullmatch(r"c.t", w)])
print("colou?r:", re.findall(r"colou?r", "color colour colouur"))
print("ab*  :", re.findall(r"ab*", "a ab abbb"))
print("ab+  :", re.findall(r"ab+", "a ab abbb"))
print("\\d{2,4}:", re.findall(r"\d{2,4}", "1 12 123 12345"))
print("cat|dog:", re.findall(r"cat|dog", "cat, dog, bird"))
print("escape a real dot:", re.findall(r"\w+\.txt", "a.txt b_txt c.txt"))
print("re.escape:", re.escape("price: $5.00?"))


print("\n=== 6. Character classes ===")
sample = "Hello big world of Python 3.14!"
print("\\d :", re.findall(r"\d", sample))
print("\\w+:", re.findall(r"\w+", sample))
print("5-letter words:", re.findall(r"\b\w{5}\b", sample))
print("capitalised words:", re.findall(r"\b[A-Z][a-z]+\b", sample))
print("not vowel/space:", "".join(re.findall(r"[^aeiou\s]", "hi you all")))
print("\\s split:", re.split(r"\s+", "tab\tand\nnewline  spaces"))


print("\n=== 7. Greedy vs lazy ===")
html = "<b>bold</b> and <i>italic</i>"
print("greedy <.*> :", re.findall(r"<.*>", html))
print("lazy   <.*?>:", re.findall(r"<.*?>", html))
quotes = 'say "hi" and "bye"'
print("greedy quotes:", re.findall(r'".*"', quotes))
print("lazy quotes  :", re.findall(r'".*?"', quotes))


print("\n=== 8. Groups and named groups ===")
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Due: 2026-12-25")
print("group(0):", m.group(0), "| group(1):", m.group(1), "| groups():", m.groups())

m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", "Due: 2026-12-25")
print("m['year']:", m["year"], "| groupdict():", m.groupdict())

print("findall with 2 groups:", re.findall(r"(\w+)=(\d+)", "a=1 b=22 c=333"))
print("non-capturing:", re.findall(r"(?:Mr|Ms|Dr)\. (\w+)", "Dr. Who and Ms. Smith"))
print("backreference in sub:", re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", "2026-12-25"))
print("named backreference:", re.sub(r"(?P<first>\w+) (?P<last>\w+)", r"\g<last>, \g<first>", "Ada Lovelace"))
# Backreference INSIDE the pattern: find doubled words
print("doubled words:", re.findall(r"\b(\w+) \1\b", "this is is a test test ok"))


print("\n=== 9. Anchors ===")
print("^Hi :", bool(re.search(r"^Hi", "Hi there")), bool(re.search(r"^Hi", "Oh, Hi")))
print("end$:", bool(re.search(r"end$", "the end")), bool(re.search(r"end$", "endless")))
print("\\bcat\\b:", re.findall(r"\bcat\b", "cat concat cat."))


print("\n=== 10. Flags ===")
print("IGNORECASE:", re.findall(r"python", "Python PYTHON python", re.I))
fruits = "apple\nbanana\navocado"
print("without MULTILINE:", re.findall(r"^a\w+", fruits))
print("with MULTILINE   :", re.findall(r"^a\w+", fruits, re.M))
print("DOTALL:", re.findall(r"start.*end", "start\nmiddle\nend", re.S))

phone = re.compile(r"""
    \(?(\d{3})\)?   # area code, brackets optional
    [\s.-]?         # optional separator
    (\d{3})         # first 3 digits
    [\s.-]?         # optional separator
    (\d{4})         # last 4 digits
""", re.X)
for p in ["(555) 123-4567", "555.123.4567", "5551234567"]:
    print(f"  VERBOSE phone {p!r:18} -> {phone.search(p).groups()}")


print("\n=== 11. re.compile ===")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
for candidate in ["a@b.com", "nope", "x.y+tag@mail.org", "bad@", "@bad.com"]:
    status = "valid" if EMAIL.fullmatch(candidate) else "invalid"
    print(f"  {candidate:20} {status}")


print("\n=== 12. Practical patterns ===")
message = """Contact ana@example.com or bob.smith@work.co.uk.
Call 555-123-4567 or 555-987-6543. Visit https://python.org today!
Prices: $5, $12.50 and $100.99. Tags: #python #regex. Server 192.168.1.10 at 14:05."""
print("emails :", EMAIL.findall(message))
print("phones :", re.findall(r"\d{3}-\d{3}-\d{4}", message))
print("urls   :", re.findall(r"https?://[^\s,!]+", message))
print("prices :", re.findall(r"\$\d+(?:\.\d{2})?", message))
print("tags   :", re.findall(r"#\w+", message))
print("ipv4   :", re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", message))
print("times  :", re.findall(r"\b(?:[01]\d|2[0-3]):[0-5]\d\b", message))


print("\n=== 13. Extracting data from a log ===")
log = """2026-12-25 10:00:01 INFO  User alice logged in
2026-12-25 10:05:22 ERROR Disk full on /dev/sda1
2026-12-25 10:07:45 WARNING Slow response 2300ms
2026-12-25 10:09:10 ERROR Timeout talking to db after 30s
2026-12-25 10:12:00 INFO  User bob logged in"""

LOG_LINE = re.compile(
    r"^(?P<date>\S+) (?P<time>\S+) (?P<level>[A-Z]+)\s+(?P<msg>.*)$", re.M
)
counts: dict[str, int] = {}
for m in LOG_LINE.finditer(log):
    counts[m["level"]] = counts.get(m["level"], 0) + 1
    if m["level"] == "ERROR":
        print(f"  ERROR at {m['time']}: {m['msg']}")
print("  level counts:", counts)
print("  users logged in:", re.findall(r"User (\w+) logged in", log))


# ---------------------------------------------------------------------------
# PART 2 - DATES AND TIMES
# ---------------------------------------------------------------------------

print("\n=== 14. date, time, datetime ===")
d = date(2026, 12, 25)
print("date:", d, "| year/month/day:", d.year, d.month, d.day)
print("weekday() (Mon=0):", d.weekday(), "| isoweekday() (Mon=1):", d.isoweekday())
t = dtime(14, 30, 15)
print("time:", t, "| hour:", t.hour, "| minute:", t.minute)
dt = datetime(2026, 12, 25, 14, 30)
print("datetime:", dt, "| .date():", dt.date(), "| .time():", dt.time())
print("replace year:", dt.replace(year=2027))
print("combine:", datetime.combine(d, t))


print("\n=== 15. now and today ===")
print("date.today()   :", date.today())
print("datetime.now() :", datetime.now())
print("now in UTC     :", datetime.now(timezone.utc))


print("\n=== 16. strftime (date -> text) ===")
dt = datetime(2026, 12, 25, 14, 5, 9)
print(dt.strftime("%d/%m/%Y"))
print(dt.strftime("%A, %d %B %Y"))
print(dt.strftime("%a %d %b %y"))
print(dt.strftime("%H:%M:%S"))
print(dt.strftime("%I:%M %p"))
print("day of year:", dt.strftime("%j"))
print(f"f-string format: {dt:%Y-%m-%d %H:%M}")


print("\n=== 17. strptime (text -> date) ===")
print(datetime.strptime("25/12/2026 14:05", "%d/%m/%Y %H:%M"))
print(datetime.strptime("Dec 31 2026", "%b %d %Y").date())
try:
    datetime.strptime("2026/12/25", "%Y-%m-%d")   # wrong separators
except ValueError as e:
    print("ValueError:", e)


print("\n=== 18. ISO format ===")
dt = datetime(2026, 12, 25, 14, 5)
iso = dt.isoformat()
print("isoformat:", iso)
print("fromisoformat:", repr(datetime.fromisoformat(iso)))
print("date.fromisoformat:", repr(date.fromisoformat("2026-12-25")))
print("ISO strings sort correctly:", sorted(["2026-12-25", "2025-01-01", "2026-02-10"]))


print("\n=== 19. timedelta arithmetic ===")
d = date(2026, 12, 25)
print("+7 days :", d + timedelta(days=7))
print("-2 weeks:", d - timedelta(weeks=2))
diff = date(2027, 1, 1) - d
print("difference:", diff, "| .days:", diff.days)
td = timedelta(hours=26, minutes=30)
print("timedelta:", td, "| days:", td.days, "| seconds:", td.seconds,
      "| total_seconds:", td.total_seconds())
start = datetime(2026, 12, 25, 9, 0)
end = datetime(2026, 12, 25, 17, 45)
print("work day length:", end - start, "=", (end - start).total_seconds() / 3600, "hours")
print("sorted dates:", sorted([date(2027, 1, 1), date(2026, 1, 1), date(2026, 6, 1)]))


def age(birthday: date, today: date) -> int:
    """Return full years between birthday and today."""
    years = today.year - birthday.year
    if (today.month, today.day) < (birthday.month, birthday.day):
        years -= 1  # birthday has not happened yet this year
    return years


print("\n=== 20. Age calculator and days until ===")
today = date(2026, 12, 25)  # fixed date so the output is always the same
print("Age of someone born 2000-12-31:", age(date(2000, 12, 31), today))
print("Age of someone born 2000-01-15:", age(date(2000, 1, 15), today))
new_year = date(today.year + 1, 1, 1)
print("Days until New Year:", (new_year - today).days)
real_today = date.today()
next_xmas = date(real_today.year, 12, 25)
if next_xmas < real_today:
    next_xmas = next_xmas.replace(year=real_today.year + 1)
print("(Real) days until next Christmas:", (next_xmas - real_today).days)


print("\n=== 21. Time zones with zoneinfo ===")
try:
    if ZoneInfo is None:
        raise ZoneInfoNotFoundError("zoneinfo missing")
    london = ZoneInfo("Europe/London")
    meeting = datetime(2026, 12, 25, 10, 0, tzinfo=london)
    print("London  :", meeting)
    print("Tokyo   :", meeting.astimezone(ZoneInfo("Asia/Tokyo")))
    print("New York:", meeting.astimezone(ZoneInfo("America/New_York")))
    print("UTC     :", meeting.astimezone(timezone.utc))
    print("naive?", datetime(2026, 1, 1).tzinfo is None, "| aware?", meeting.tzinfo is not None)
except ZoneInfoNotFoundError:
    print("Time zone data not found. On Windows run: pip install tzdata")

# The fixed-offset timezone class works everywhere, no data needed:
india = timezone(timedelta(hours=5, minutes=30))
print("Fixed offset +05:30:", datetime(2026, 12, 25, 10, 0, tzinfo=timezone.utc).astimezone(india))
try:
    datetime.now() < datetime.now(timezone.utc)
except TypeError as e:
    print("TypeError:", e)


print("\n=== 22. calendar module ===")
print("isleap(2028):", calendar.isleap(2028), "| isleap(2026):", calendar.isleap(2026))
first_weekday, num_days = calendar.monthrange(2026, 2)
print("Feb 2026 starts on", calendar.day_name[first_weekday], "and has", num_days, "days")
print("month_name[12]:", calendar.month_name[12])
print(calendar.month(2026, 12))


print("=== 23. Timestamps (time module) ===")
print("time.time() now:", round(time.time()))
print("timestamp 0 =", datetime.fromtimestamp(0, tz=timezone.utc))
print("2026-12-25 UTC as timestamp:", datetime(2026, 12, 25, tzinfo=timezone.utc).timestamp())

print("\nDone! All Day 25 examples ran.")

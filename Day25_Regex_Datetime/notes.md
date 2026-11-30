# Day 25 — Regular Expressions and `datetime`

**Date:** Friday 25 Dec 2026 · **Time:** ~3 hours

## 🎯 Today's goals
- Understand what a **regular expression** (regex) is and when to use one
- Use the `re` functions: `match`, `search`, `fullmatch`, `findall`, `finditer`, `sub`, `split`, `compile`
- Read and write patterns with metacharacters, character classes, quantifiers, groups and anchors
- Know the difference between **greedy** and **lazy** matching
- Use **raw strings** (`r"..."`) for every pattern
- Work with dates and times: `date`, `time`, `datetime`, `timedelta`
- Convert between text and dates with `strftime` / `strptime` and ISO format
- Do date arithmetic (age, days until an event) and handle **time zones** with `zoneinfo`
- Use the `calendar` module

---

## Part 1 — Regular expressions

### 1.1 What is a regex?

A **regular expression** is a small "search language" for text. Instead of searching for one exact word,
you describe a **shape** of text.

> **Analogy:** `str.find("cat")` is like looking for one specific person in a crowd.
> A regex is like saying "find every person who is wearing a red hat and is taller than 1.80 m".

Examples of "shapes":
- "three digits, a dash, four digits" → `\d{3}-\d{4}`
- "a word that starts with a capital letter" → `[A-Z][a-z]*`
- "an email-like thing" → `[\w.+-]+@[\w-]+(?:\.[\w-]+)+`

Use regex when **string methods are not enough**. If `"abc" in text` or `text.startswith("x")` works, use that — it is simpler.

### 1.2 Raw strings — always use `r"..."`

In normal Python strings, the backslash `\` is special (`"\n"` is a new line). Regex also uses `\` a lot
(`\d`, `\w`, `\b`). To stop Python from changing your backslashes, write patterns as **raw strings**:

```python
print("\bhello")    # \b is a "backspace" character for Python!  -> strange output
print(r"\bhello")   # \bhello   (the raw string keeps the backslash)
```

✅ Rule: **every regex pattern is written as `r"..."`.**

### 1.3 The main functions

```python
import re

text = "Order 66 shipped on 2026-12-25, order 7 on 2026-12-31."

re.search(r"\d+", text)        # <re.Match object; span=(6, 8), match='66'>  first match ANYWHERE
re.match(r"\d+", text)         # None        -> match() only checks the START of the string
re.match(r"Order", text)       # <re.Match object; span=(0, 5), match='Order'>
re.fullmatch(r"\d+", "2026")   # match       -> the WHOLE string must match
re.findall(r"\d+", text)       # ['66', '2026', '12', '25', '7', '2026', '12', '31']
re.sub(r"\d", "#", "a1b22")    # 'a#b##'     -> replace
re.split(r"[,;]\s*", "a, b;c") # ['a', 'b', 'c']
```

| Function | Returns | Use it for |
|---|---|---|
| `re.match(p, s)` | Match or `None` | Does `s` **start** with the pattern? |
| `re.search(p, s)` | Match or `None` | Is the pattern **anywhere** in `s`? (first one) |
| `re.fullmatch(p, s)` | Match or `None` | Is **all of** `s` exactly the pattern? (validation!) |
| `re.findall(p, s)` | list of strings | Get **all** matches as text |
| `re.finditer(p, s)` | iterator of Match | All matches, with positions and groups (memory friendly) |
| `re.sub(p, repl, s)` | new string | Search and replace |
| `re.split(p, s)` | list | Split on a pattern |
| `re.compile(p)` | Pattern object | Reuse one pattern many times |

**The Match object:**

```python
m = re.search(r"\d+", "abc 123 def")
m.group()   # '123'       the matched text (same as m.group(0))
m.start()   # 4
m.end()     # 7
m.span()    # (4, 7)
```

Always check for `None` before using a match:

```python
m = re.search(r"\d+", "no numbers here")
if m:
    print(m.group())
else:
    print("not found")       # not found
```

Or use the walrus operator `:=`:

```python
if (m := re.search(r"\d+", "room 42")):
    print(m.group())          # 42
```

### 1.4 Metacharacters — the special symbols

| Symbol | Meaning | Example | Matches |
|---|---|---|---|
| `.` | any character except newline | `c.t` | cat, cut, c9t |
| `^` | start of string | `^Hi` | "Hi there" |
| `$` | end of string | `end$` | "the end" |
| `*` | 0 or more | `ab*` | a, ab, abbb |
| `+` | 1 or more | `ab+` | ab, abbb |
| `?` | 0 or 1 (optional) | `colou?r` | color, colour |
| `{n}` | exactly n | `\d{4}` | 2026 |
| `{n,m}` | n to m | `\d{2,4}` | 12, 123, 1234 |
| `[]` | one char from a set | `[aeiou]` | a vowel |
| `|` | OR | `cat|dog` | cat or dog |
| `()` | group | `(ab)+` | ab, abab |
| `\` | escape | `\.` | a real dot |

To match a metacharacter literally, escape it: `\.` `\$` `\(` `\?`. Or use `re.escape()`:

```python
re.escape("price: $5.00?")   # 'price:\\ \\$5\\.00\\?'
```

### 1.5 Character classes

| Pattern | Meaning |
|---|---|
| `\d` | a digit `[0-9]` |
| `\D` | NOT a digit |
| `\w` | a "word" char: letter, digit or `_` |
| `\W` | NOT a word char |
| `\s` | whitespace (space, tab, newline) |
| `\S` | NOT whitespace |
| `\b` | word boundary (edge of a word, zero width) |
| `[abc]` | a, b or c |
| `[a-z]` | any lowercase letter |
| `[A-Za-z0-9]` | letter or digit |
| `[^abc]` | anything **except** a, b, c (`^` inside `[]` means NOT) |

```python
re.findall(r"\b\w{5}\b", "Hello big world of Python")   # ['Hello', 'world']
re.findall(r"[^aeiou\s]", "hi you")                       # ['h', 'y']
```

### 1.6 Quantifiers: greedy vs lazy

By default `*`, `+`, `?`, `{n,m}` are **greedy**: they take **as much as possible**.
Add `?` after them to make them **lazy**: take **as little as possible**.

> **Analogy:** a greedy person takes the whole cake; a lazy (polite) person takes the smallest piece that still counts.

```python
html = "<b>bold</b> and <i>italic</i>"

re.findall(r"<.*>", html)    # ['<b>bold</b> and <i>italic</i>']   greedy: one huge match
re.findall(r"<.*?>", html)   # ['<b>', '</b>', '<i>', '</i>']        lazy: smallest matches
```

| Greedy | Lazy |
|---|---|
| `*` | `*?` |
| `+` | `+?` |
| `?` | `??` |
| `{n,m}` | `{n,m}?` |

### 1.7 Groups and named groups

Parentheses `( )` **capture** part of the match so you can pull it out.

```python
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Due: 2026-12-25")
m.group(0)   # '2026-12-25'  (whole match)
m.group(1)   # '2026'
m.groups()   # ('2026', '12', '25')
```

**Named groups** `(?P<name>...)` are easier to read:

```python
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", "Due: 2026-12-25")
m["year"]        # '2026'
m.groupdict()    # {'year': '2026', 'month': '12', 'day': '25'}
```

**`findall` with groups** returns only the groups:

```python
re.findall(r"(\w+)=(\d+)", "a=1 b=22")   # [('a', '1'), ('b', '22')]
```

**Non-capturing group** `(?:...)` groups without capturing (useful with `|` or quantifiers):

```python
re.findall(r"(?:Mr|Ms|Dr)\. (\w+)", "Dr. Who and Ms. Smith")   # ['Who', 'Smith']
```

**Backreferences** in `sub`: use `\1` or `\g<name>` to reuse a group:

```python
re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", "2026-12-25")   # '25/12/2026'
```

You can also pass a **function** as the replacement:

```python
re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "3 apples, 10 pears")   # '6 apples, 20 pears'
```

### 1.8 Anchors

| Anchor | Meaning |
|---|---|
| `^` | start of string (or of each line with `re.M`) |
| `$` | end of string (or of each line with `re.M`) |
| `\A` | start of string only |
| `\Z` | end of string only |
| `\b` | word boundary |

```python
re.findall(r"\bcat\b", "cat concat cat.")   # ['cat', 'cat']  (not inside "concat")
```

### 1.9 Flags

| Flag | Short | What it does |
|---|---|---|
| `re.IGNORECASE` | `re.I` | ignore upper/lower case |
| `re.MULTILINE` | `re.M` | `^` and `$` work on every line |
| `re.DOTALL` | `re.S` | `.` also matches newline |
| `re.VERBOSE` | `re.X` | allow spaces and `# comments` inside the pattern |

Combine flags with `|`: `re.I | re.M`.

```python
re.findall(r"python", "Python PYTHON python", re.I)   # ['Python', 'PYTHON', 'python']

text = "apple\nbanana\navocado"
re.findall(r"^a\w+", text, re.M)                       # ['apple', 'avocado']
```

`re.VERBOSE` makes long patterns readable:

```python
phone = re.compile(r"""
    \(?(\d{3})\)?   # area code, brackets optional
    [\s.-]?         # optional separator
    (\d{3})         # first 3 digits
    [\s.-]?
    (\d{4})         # last 4 digits
""", re.X)
phone.search("Call (555) 123-4567").groups()   # ('555', '123', '4567')
```

### 1.10 `re.compile` — reuse a pattern

If you use the same pattern many times (for example in a loop), compile it once:

```python
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
for line in ["a@b.com", "nope", "x.y@mail.org"]:
    if EMAIL.fullmatch(line):
        print("valid:", line)
# valid: a@b.com
# valid: x.y@mail.org
```

A compiled pattern has the same methods: `.search()`, `.findall()`, `.sub()`, ...

### 1.11 Practical patterns

| What | Pattern (simple version) |
|---|---|
| Email | `[\w.+-]+@[\w-]+(?:\.[\w-]+)+` |
| Phone (555-123-4567) | `\d{3}-\d{3}-\d{4}` |
| Date ISO (2026-12-25) | `\d{4}-\d{2}-\d{2}` |
| Time (14:05) | `([01]\d|2[0-3]):[0-5]\d` |
| Hashtag | `#\w+` |
| URL (simple) | `https?://\S+` |
| IPv4 (simple) | `\b(?:\d{1,3}\.){3}\d{1,3}\b` |
| Price ($12.50) | `\$\d+(?:\.\d{2})?` |

⚠️ Real email validation is very complex. These are "good enough" patterns for learning and for most scripts.

**Extracting data from logs** — a very common job:

```python
log = """2026-12-25 10:00:01 INFO  User alice logged in
2026-12-25 10:05:22 ERROR Disk full on /dev/sda1
2026-12-25 10:07:45 WARNING Slow response 2300ms"""

pattern = re.compile(r"^(?P<date>\S+) (?P<time>\S+) (?P<level>\w+)\s+(?P<msg>.*)$", re.M)
for m in pattern.finditer(log):
    if m["level"] == "ERROR":
        print(m["time"], m["msg"])
# 10:05:22 Disk full on /dev/sda1
```

---

## Part 2 — Dates and times

### 2.1 The main classes in `datetime`

| Class | Holds | Example |
|---|---|---|
| `date` | year, month, day | `date(2026, 12, 25)` |
| `time` | hour, minute, second, microsecond | `time(14, 30)` |
| `datetime` | date + time | `datetime(2026, 12, 25, 14, 30)` |
| `timedelta` | a **duration** (difference) | `timedelta(days=3, hours=2)` |
| `timezone` / `ZoneInfo` | time zone info | `ZoneInfo("Europe/London")` |

```python
from datetime import date, time, datetime, timedelta

d = date(2026, 12, 25)
d.year, d.month, d.day        # (2026, 12, 25)
d.weekday()                   # 4      (Monday=0 ... Sunday=6)
d.isoweekday()                # 5      (Monday=1 ... Sunday=7)

t = time(14, 30, 15)
t.hour, t.minute              # (14, 30)

dt = datetime(2026, 12, 25, 14, 30)
dt.date()                     # date(2026, 12, 25)
dt.time()                     # time(14, 30)
```

⚠️ The name is confusing: the **module** is `datetime` and it contains a **class** also called `datetime`.
Most people write `from datetime import datetime, date, timedelta`.

### 2.2 Now and today

```python
date.today()        # e.g. 2026-12-25
datetime.now()      # e.g. 2026-12-25 09:41:07.123456   (local time, "naive")
```

### 2.3 `strftime` — date → text

"str-**f**-time" = **f**ormat time. You choose the format with `%` codes.

```python
dt = datetime(2026, 12, 25, 14, 5)
dt.strftime("%d/%m/%Y")             # '25/12/2026'
dt.strftime("%A, %d %B %Y")         # 'Friday, 25 December 2026'
dt.strftime("%H:%M")                # '14:05'
dt.strftime("%I:%M %p")             # '02:05 PM'
f"{dt:%Y-%m-%d}"                    # '2026-12-25'   (works in f-strings too!)
```

| Code | Meaning | Example |
|---|---|---|
| `%Y` | year, 4 digits | 2026 |
| `%y` | year, 2 digits | 26 |
| `%m` | month 01–12 | 12 |
| `%B` / `%b` | month name full / short | December / Dec |
| `%d` | day 01–31 | 25 |
| `%A` / `%a` | weekday full / short | Friday / Fri |
| `%H` | hour 00–23 | 14 |
| `%I` | hour 01–12 | 02 |
| `%p` | AM/PM | PM |
| `%M` | minute | 05 |
| `%S` | second | 09 |
| `%j` | day of year | 359 |
| `%Z` / `%z` | zone name / UTC offset | CET / +0100 |

### 2.4 `strptime` — text → date

"str-**p**-time" = **p**arse time. The format must **exactly** describe the input text.

```python
datetime.strptime("25/12/2026 14:05", "%d/%m/%Y %H:%M")
# datetime.datetime(2026, 12, 25, 14, 5)

datetime.strptime("2026-12-25", "%Y-%m-%d").date()
# datetime.date(2026, 12, 25)
```

If the text does not match the format you get `ValueError` — catch it when the text comes from a user.

> **Memory trick:** str**f**time = **f**ormat (to string), str**p**time = **p**arse (from string).

### 2.5 ISO 8601 format

ISO format (`YYYY-MM-DDTHH:MM:SS`) is the international standard. Use it for files, JSON and APIs.

```python
dt = datetime(2026, 12, 25, 14, 5)
dt.isoformat()                               # '2026-12-25T14:05:00'
datetime.fromisoformat("2026-12-25T14:05")   # datetime(2026, 12, 25, 14, 5)
date.fromisoformat("2026-12-25")             # date(2026, 12, 25)
```

✅ ISO strings also sort correctly as plain text!

### 2.6 `timedelta` — arithmetic with dates

```python
from datetime import date, timedelta

d = date(2026, 12, 25)
d + timedelta(days=7)                 # date(2027, 1, 1)
d - timedelta(weeks=2)                # date(2026, 12, 11)

diff = date(2027, 1, 1) - d           # subtracting two dates gives a timedelta
diff.days                             # 7

td = timedelta(hours=26, minutes=30)
td.days, td.seconds                   # (1, 9000)
td.total_seconds()                    # 95400.0
```

`timedelta` has no `months` or `years` (months have different lengths!). For "add one month" you must
handle it yourself, or use the third-party `python-dateutil` library.

**Age calculator:**

```python
def age(birthday: date, today: date) -> int:
    years = today.year - birthday.year
    # subtract 1 if the birthday has not happened yet this year
    if (today.month, today.day) < (birthday.month, birthday.day):
        years -= 1
    return years

age(date(2000, 12, 31), date(2026, 12, 25))   # 25
```

**Days until an event:**

```python
today = date(2026, 12, 25)
new_year = date(today.year + 1, 1, 1)
(new_year - today).days   # 7
```

Comparing dates works with `<`, `>`, `==`, and you can `sorted()` a list of dates.

### 2.7 Time zones with `zoneinfo`

A `datetime` without zone information is **naive**. A `datetime` with zone information is **aware**.

> **Analogy:** "Meet at 10:00" is naive — 10:00 where? "Meet at 10:00 London time" is aware.

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

meeting = datetime(2026, 12, 25, 10, 0, tzinfo=ZoneInfo("Europe/London"))
meeting.astimezone(ZoneInfo("Asia/Tokyo"))         # 2026-12-25 19:00:00+09:00
meeting.astimezone(ZoneInfo("America/New_York"))   # 2026-12-25 05:00:00-05:00

datetime.now(timezone.utc)                          # current time in UTC (aware)
```

Rules of thumb:
- **Store** times in UTC; **show** them in the user's local zone.
- Don't mix naive and aware datetimes — comparing them raises `TypeError`.
- 💡 On **Windows**, `zoneinfo` needs time zone data. If you get `ZoneInfoNotFoundError`, run
  `pip install tzdata` once. (Linux/macOS already have the data.)

### 2.8 The `calendar` module

```python
import calendar

calendar.isleap(2028)               # True
calendar.monthrange(2026, 2)        # (calendar.SUNDAY, 28) -> first weekday (Sunday=6), number of days
calendar.day_name[0]                # 'Monday'
calendar.month_name[12]             # 'December'
print(calendar.month(2026, 12))
#    December 2026
# Mo Tu We Th Fr Sa Su
#     1  2  3  4  5  6
#  7  8  9 10 11 12 13
# 14 15 16 17 18 19 20
# 21 22 23 24 25 26 27
# 28 29 30 31
```

### 2.9 Measuring time: `time` module (quick note)

```python
import time
time.time()          # seconds since 1 Jan 1970 (a "timestamp"), e.g. 1798185600.12
time.perf_counter()  # best for measuring how long code takes (more on Day 29)
datetime.fromtimestamp(0, tz=timezone.utc)   # 1970-01-01 00:00:00+00:00
```

---

## ⚠️ Common mistakes

**1. Forgetting the raw string**
```python
# ❌ Wrong: "\b" becomes a backspace character, the pattern finds nothing
re.findall("\bcat\b", "a cat")    # []
# ✅ Right
re.findall(r"\bcat\b", "a cat")   # ['cat']
```

**2. Using `match` when you mean `search`**
```python
# ❌ match only looks at the start
re.match(r"\d+", "Room 42")       # None
# ✅ search looks everywhere
re.search(r"\d+", "Room 42")      # <re.Match ... match='42'>
```

**3. Using `search` for validation**
```python
# ❌ "abc123xyz" passes because search finds "123" somewhere inside
bool(re.search(r"\d+", "abc123xyz"))     # True
# ✅ fullmatch checks the whole string
bool(re.fullmatch(r"\d+", "abc123xyz"))  # False
```

**4. Not checking for `None`**
```python
# ❌ AttributeError: 'NoneType' object has no attribute 'group'
re.search(r"\d+", "none").group()
# ✅
m = re.search(r"\d+", "none")
value = m.group() if m else None
```

**5. Greedy when you need lazy**
```python
# ❌ re.findall(r'".*"', 'say "hi" and "bye"')  -> ['"hi" and "bye"']
# ✅ re.findall(r'".*?"', 'say "hi" and "bye"') -> ['"hi"', '"bye"']
```

**6. Unescaped dot**
```python
# ❌ r"file.txt" also matches "file_txt" and "fileAtxt"
# ✅ r"file\.txt"
```

**7. Mixing up strftime / strptime and the format codes**
```python
# ❌ %M is MINUTE, not month
datetime(2026, 12, 25).strftime("%Y-%M-%d")   # '2026-00-25'
# ✅ %m is month
datetime(2026, 12, 25).strftime("%Y-%m-%d")   # '2026-12-25'
```

**8. Comparing naive and aware datetimes**
```python
# ❌ TypeError: can't compare offset-naive and offset-aware datetimes
datetime.now() < datetime.now(timezone.utc)
# ✅ make both aware
datetime.now(timezone.utc) < datetime.now(timezone.utc)
```

**9. `import datetime` then `datetime.now()`**
```python
import datetime
# ❌ datetime.now()  -> AttributeError: module 'datetime' has no attribute 'now'
# ✅ datetime.datetime.now()   or   from datetime import datetime
```

---

## 📋 Cheat sheet

```python
import re
re.search(p, s)  re.match(p, s)  re.fullmatch(p, s)
re.findall(p, s) re.finditer(p, s) re.sub(p, repl, s) re.split(p, s)
pat = re.compile(p, re.I | re.M)
m.group() m.group(1) m["name"] m.groups() m.groupdict() m.span()

.  any char    \d digit   \w word char   \s space   \b word edge
^  start       $  end     [abc] set      [^abc] not in set
*  0+          +  1+      ?  0/1         {n,m}  n to m      *? +? lazy
(...) group    (?P<name>...) named      (?:...) no capture    a|b  or
Flags: re.I ignorecase, re.M multiline, re.S dotall, re.X verbose

from datetime import date, time, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
date.today()  datetime.now()  datetime.now(timezone.utc)
dt.strftime("%Y-%m-%d %H:%M")            # date -> text
datetime.strptime(s, "%d/%m/%Y")         # text -> date
dt.isoformat()  datetime.fromisoformat(s)
d2 - d1 -> timedelta  (.days, .total_seconds())
d + timedelta(days=7, hours=3)
dt.replace(tzinfo=ZoneInfo("Europe/Paris"))   dt.astimezone(ZoneInfo("Asia/Tokyo"))
import calendar: isleap, monthrange, month, day_name, month_name
```

---

## 💼 Interview questions

**Q1. What is the difference between `re.match`, `re.search` and `re.fullmatch`?**
`match` checks only at the start of the string, `search` finds the first match anywhere, `fullmatch`
requires the whole string to match. Use `fullmatch` for validation.

**Q2. Why do we use raw strings for regex patterns?**
Because Python processes backslash escapes in normal strings (`"\b"` becomes a backspace). Raw strings
keep the backslashes so the `re` module receives them unchanged.

**Q3. What is the difference between greedy and lazy quantifiers?**
Greedy (`*`, `+`) match as much text as possible; lazy (`*?`, `+?`) match as little as possible.
Example: `<.*>` vs `<.*?>` on HTML tags.

**Q4. What does `findall` return when the pattern has groups?**
A list of the groups only: a list of strings for one group, a list of tuples for several groups.

**Q5. What is the difference between a naive and an aware datetime?**
A naive datetime has no time zone (`tzinfo is None`); an aware one has. You cannot compare or subtract
naive and aware datetimes. Best practice: store in UTC, convert for display.

**Q6. `strftime` vs `strptime`?**
`strftime` formats a date object into a string; `strptime` parses a string into a datetime using a format.

**Q7. Why is there no `timedelta(months=1)`?**
Because months have different lengths (28–31 days), so "one month" is not a fixed duration.
`timedelta` only stores days, seconds and microseconds.

**Q8. When should you compile a regex?**
When you use the same pattern many times. It makes code cleaner and avoids re-parsing (Python also caches
recent patterns, so the speed gain is small, but readability is a real gain).

---

## ✅ Checklist before moving on

- [ ] I always write patterns as `r"..."`
- [ ] I can explain `match` vs `search` vs `fullmatch`
- [ ] I can use `findall`, `finditer`, `sub` (with `\1` and with a function) and `split`
- [ ] I know `\d \w \s \b . ^ $ [] [^] * + ? {n,m}`
- [ ] I can show greedy vs lazy with an example
- [ ] I can use named groups and `groupdict()`
- [ ] I can parse a log file with a compiled regex
- [ ] I can create `date`, `datetime`, `timedelta` objects and do arithmetic
- [ ] I know the main `strftime` codes and can parse text with `strptime`
- [ ] I can convert a time between time zones with `zoneinfo`
- [ ] I solved the exercises without looking at the solutions

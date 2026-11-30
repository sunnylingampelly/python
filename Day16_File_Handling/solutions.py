"""
Day 16 - Solutions: File Handling
All files go to sample_data/ next to this script. Safe to run many times.
"""

import csv
import json
from pathlib import Path

DATA = Path(__file__).parent / "sample_data"
DATA.mkdir(exist_ok=True)

# Exercise 1 - write with "w", then read()
print("\n--- Exercise 1 ---")
days_file = DATA / "days.txt"
with open(days_file, "w", encoding="utf-8") as f:   # "w" starts fresh every run
    f.write("Monday\nTuesday\nWednesday\n")
with open(days_file, encoding="utf-8") as f:
    print(f.read(), end="")       # the file already ends with \n

# Exercise 2 - append, then readlines()
print("\n--- Exercise 2 ---")
with open(days_file, "a", encoding="utf-8") as f:
    f.write("Thursday\n")
with open(days_file, encoding="utf-8") as f:
    lines = f.readlines()
print(len(lines), "lines")
print("Last:", lines[-1].strip())

# Exercise 3 - pathlib one-liners
print("\n--- Exercise 3 ---")
hello = DATA / "hello.txt"
hello.write_text("Hello, pathlib!", encoding="utf-8")
print(hello.read_text(encoding="utf-8"))
print(hello.name, hello.stem, hello.suffix)

# Exercise 4 - loop over the file line by line
print("\n--- Exercise 4 ---")
with open(days_file, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        day = line.strip()
        print(f"{number}. {day} ({len(day)})")

# Exercise 5 - mkdir + glob
print("\n--- Exercise 5 ---")
notes_dir = DATA / "notes"
notes_dir.mkdir(exist_ok=True)
for name in ["a.txt", "b.txt", "c.md"]:
    (notes_dir / name).write_text(f"This is {name}\n", encoding="utf-8")
print(sorted(p.name for p in notes_dir.glob("*.txt")))

# Exercise 6 - csv.writer / csv.reader
print("\n--- Exercise 6 ---")
score_rows = [["name", "score"], ["Ana", 88], ["Bob", 72], ["Chen", 95]]
scores_file = DATA / "scores.csv"
with open(scores_file, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(score_rows)
with open(scores_file, newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)                               # skip the header
    scores = [int(row[1]) for row in reader]   # strings -> int
print(f"Average: {sum(scores) / len(scores):.1f}")

# Exercise 7 - DictWriter / DictReader
print("\n--- Exercise 7 ---")
inventory = [
    {"item": "pens", "qty": 120},
    {"item": "notebooks", "qty": 8},
    {"item": "staplers", "qty": 3},
    {"item": "folders", "qty": 45},
]
inv_csv = DATA / "inventory.csv"
with open(inv_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["item", "qty"])
    writer.writeheader()
    writer.writerows(inventory)
with open(inv_csv, newline="", encoding="utf-8") as f:
    low = [row["item"] for row in csv.DictReader(f) if int(row["qty"]) < 10]
print("Low stock:", low)

# Exercise 8 - dumps / loads
print("\n--- Exercise 8 ---")
person = {"name": "Ravi", "age": 28, "hobbies": ["chess", "cricket"], "married": False}
text = json.dumps(person, indent=2)
print(text)
back = json.loads(text)
print(back["hobbies"][1])

# Exercise 9 - dump / load / update / save again
print("\n--- Exercise 9 ---")
person_file = DATA / "person.json"
with open(person_file, "w", encoding="utf-8") as f:
    json.dump(person, f, indent=2)
with open(person_file, encoding="utf-8") as f:
    data = json.load(f)
data["age"] = 29
data["city"] = "Pune"
with open(person_file, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
with open(person_file, encoding="utf-8") as f:
    print(json.load(f))

# Exercise 10 - safe read with a default
print("\n--- Exercise 10 ---")


def read_or_default(path, default):
    """Return the file's text, or default if it doesn't exist."""
    path = Path(path)
    if not path.exists():
        return default
    return path.read_text(encoding="utf-8")


print(read_or_default(days_file, "(no file)").splitlines()[0])
print(read_or_default(DATA / "nope.txt", "(no file)"))

# Exercise 11 - log analyser
print("\n--- Exercise 11 ---")
log_text = """2026-12-16 09:00:01 INFO Server started
2026-12-16 09:05:12 WARNING Disk space low
2026-12-16 09:07:45 ERROR Database connection failed
2026-12-16 09:08:00 INFO Retrying connection
2026-12-16 09:08:05 ERROR Database connection failed
2026-12-16 09:10:00 INFO Connection restored
"""
log_file = DATA / "app.log"
errors_file = DATA / "errors.log"
log_file.write_text(log_text, encoding="utf-8")

counts = {}
with open(log_file, encoding="utf-8") as src, open(errors_file, "w", encoding="utf-8") as dst:
    for line in src:
        parts = line.split()
        if len(parts) < 3:
            continue                    # skip empty or broken lines
        level = parts[2]                # date, time, LEVEL, message...
        counts[level] = counts.get(level, 0) + 1
        if level == "ERROR":
            dst.write(line)             # line already ends with \n
print(counts)
with open(errors_file, encoding="utf-8") as f:
    print("errors.log has", sum(1 for _ in f), "lines")

# Exercise 12 - CSV -> JSON converter
print("\n--- Exercise 12 ---")
with open(inv_csv, newline="", encoding="utf-8") as f:
    items = []
    for row in csv.DictReader(f):
        qty = int(row["qty"])
        items.append({"item": row["item"], "qty": qty, "reorder": qty < 10})
inv_json = DATA / "inventory.json"
inv_json.write_text(json.dumps(items, indent=2), encoding="utf-8")

loaded = json.loads(inv_json.read_text(encoding="utf-8"))
print("Total qty:", sum(i["qty"] for i in loaded))
print("Reorder:", [i["item"] for i in loaded if i["reorder"]])

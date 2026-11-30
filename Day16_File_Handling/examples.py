"""
Day 16 - File Handling: text, CSV, JSON, pathlib and with
Run: python examples.py
All files are written to the sample_data/ folder next to this script.
The script recreates its files every run, so it always works.
"""

import csv
import json
import os
from pathlib import Path

# The folder of THIS script, no matter where you run python from
HERE = Path(__file__).parent
DATA = HERE / "sample_data"
DATA.mkdir(exist_ok=True)          # create the folder if needed

print("\n=== 1. Paths with pathlib ===")
notes_file = DATA / "shopping.txt"     # "/" joins paths
print("Script folder:", HERE.name)
print("Data folder:  ", DATA.relative_to(HERE))
print("File name:", notes_file.name, "| stem:", notes_file.stem, "| suffix:", notes_file.suffix)
print("Parent folder name:", notes_file.parent.name)

print("\n=== 2. Writing text (mode 'w') ===")
with open(notes_file, "w", encoding="utf-8") as f:
    f.write("milk\n")                       # write() does not add \n
    f.write("bread\n")
    f.writelines(["eggs\n", "rice\n"])      # writes each string
    print("cheese", file=f)                 # print() adds \n for you
print("File closed after with?", f.closed)
print("Size in bytes:", notes_file.stat().st_size)

print("\n=== 3. Appending (mode 'a') ===")
with open(notes_file, "a", encoding="utf-8") as f:
    f.write("apples\n")
print("Added 'apples' at the end")

print("\n=== 4. Reading: read() ===")
with open(notes_file, encoding="utf-8") as f:     # "r" is the default mode
    content = f.read()
print(repr(content))
print("Number of lines:", len(content.splitlines()))

print("\n=== 5. Reading: readline() and the cursor ===")
with open(notes_file, encoding="utf-8") as f:
    print("1st readline:", repr(f.readline()))
    print("2nd readline:", repr(f.readline()))
    rest = f.read()                          # continues from the cursor
    print("Rest:", rest.split())
    print("read() at the end:", repr(f.read()))   # cursor is at the end -> ""
    f.seek(0)                                # move the cursor back to the start
    print("After seek(0):", repr(f.readline()))

print("\n=== 6. Reading: readlines() ===")
with open(notes_file, encoding="utf-8") as f:
    lines = f.readlines()
print(lines)
print("Cleaned:", [line.strip() for line in lines])

print("\n=== 7. Best way: loop over the file ===")
with open(notes_file, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(f"  {number}. {line.strip()}")

print("\n=== 8. Mode 'x' (create only if new) ===")
unique_file = DATA / "created_once.txt"
unique_file.unlink(missing_ok=True)          # delete so the demo works every run
with open(unique_file, "x", encoding="utf-8") as f:
    f.write("I was created with mode x\n")
print("Created:", unique_file.name)
try:
    open(unique_file, "x", encoding="utf-8")
except FileExistsError:
    print("Second 'x' open failed: FileExistsError (the file already exists)")

print("\n=== 9. UTF-8 text ===")
intl = DATA / "international.txt"
intl.write_text("café, niño, 5 €, Zürich\n", encoding="utf-8")   # one-line write
print("Read back:", intl.read_text(encoding="utf-8").strip())

print("\n=== 10. Binary mode ('rb' / 'wb') ===")
raw = intl.read_bytes()                      # same as open(intl, "rb").read()
print("First 10 bytes:", raw[:10])
copy = DATA / "international_copy.txt"
with open(intl, "rb") as src, open(copy, "wb") as dst:
    dst.write(src.read())                    # copy any file byte by byte
print("Copy identical?", copy.read_bytes() == raw)

print("\n=== 11. More pathlib: mkdir, glob, exists ===")
reports = DATA / "reports" / "2026"
reports.mkdir(parents=True, exist_ok=True)   # nested folders, no error if they exist
for month in ["jan", "feb", "mar"]:
    (reports / f"{month}.txt").write_text(f"Report for {month}\n", encoding="utf-8")
print("Text files in sample_data:", sorted(p.name for p in DATA.glob("*.txt")))
print("All .txt files (recursive):", len(list(DATA.rglob("*.txt"))))
print("reports is a folder?", reports.is_dir(), "| jan.txt is a file?", (reports / "jan.txt").is_file())
print("New suffix:", (reports / "jan.txt").with_suffix(".bak").name)

print("\n=== 12. os vs pathlib ===")
old_style = os.path.join(str(DATA), "shopping.txt")
print("os.path.basename:", os.path.basename(old_style), "| Path.name:", notes_file.name)
print("os.path.exists:  ", os.path.exists(old_style), "| Path.exists:", notes_file.exists())
print("os.path.splitext:", os.path.splitext(old_style)[1], "| Path.suffix:", notes_file.suffix)

print("\n=== 13. CSV: csv.writer and csv.reader ===")
people_csv = DATA / "people.csv"
rows = [
    ["name", "age", "city"],
    ["Ana", 30, "Lima"],
    ["Bob", 25, "New York, NY"],       # comma inside a value - csv adds quotes
    ["Chen", 35, "Shanghai"],
]
with open(people_csv, "w", newline="", encoding="utf-8") as f:   # newline="" for csv!
    writer = csv.writer(f)
    writer.writerows(rows)
print("Raw file content:")
print(people_csv.read_text(encoding="utf-8"))

with open(people_csv, newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)            # first row is the header
    print("Header:", header)
    ages = []
    for row in reader:
        print("Row:", row)
        ages.append(int(row[1]))     # values are strings - convert!
print("Average age:", sum(ages) / len(ages))

print("\n=== 14. CSV: DictWriter and DictReader ===")
products_csv = DATA / "products.csv"
products = [
    {"name": "Laptop", "price": 899.99, "stock": 5},
    {"name": "Mouse", "price": 19.5, "stock": 40},
    {"name": "Monitor", "price": 189.0, "stock": 0},
]
with open(products_csv, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "price", "stock"])
    writer.writeheader()
    writer.writerows(products)

with open(products_csv, newline="", encoding="utf-8") as f:
    loaded = list(csv.DictReader(f))
print("First row as dict:", loaded[0])
for row in loaded:
    value = float(row["price"]) * int(row["stock"])
    print(f"  {row['name']:<8} stock value: {value:>9.2f}")
print("Out of stock:", [r["name"] for r in loaded if int(r["stock"]) == 0])

print("\n=== 15. JSON: dumps and loads (strings) ===")
profile = {
    "name": "Ana",
    "age": 30,
    "skills": ["Python", "SQL"],
    "active": True,
    "manager": None,
}
text = json.dumps(profile)
print("dumps:", text)
print("Type:", type(text).__name__)
back = json.loads(text)
print("loads -> skills[0]:", back["skills"][0], "| type:", type(back).__name__)
print("Pretty (indent=2):")
print(json.dumps(profile, indent=2))

print("\n=== 16. JSON: dump and load (files) ===")
tasks_json = DATA / "tasks.json"
tasks = [
    {"id": 1, "title": "Learn files", "done": True},
    {"id": 2, "title": "Learn JSON", "done": False},
    {"id": 3, "title": "Café visit", "done": False},
]
with open(tasks_json, "w", encoding="utf-8") as f:
    json.dump(tasks, f, indent=2, ensure_ascii=False)
with open(tasks_json, encoding="utf-8") as f:
    loaded_tasks = json.load(f)
print("Loaded equals original?", loaded_tasks == tasks)
print("Open tasks:", [t["title"] for t in loaded_tasks if not t["done"]])

print("JSON keys become strings:", json.loads(json.dumps({1: "one"})))
print("Tuples become lists:     ", json.loads(json.dumps({"point": (3, 4)})))

print("\n=== 17. Save / load pattern ===")
def save_data(data, path):
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def load_data(path):
    if not path.exists():
        return []            # first run - no file yet
    return json.loads(path.read_text(encoding="utf-8"))


settings_file = DATA / "counter.json"
settings_file.unlink(missing_ok=True)     # start fresh for the demo
counter = load_data(settings_file)
print("First load (no file):", counter)
counter.append("run 1")
save_data(counter, settings_file)
print("Second load:", load_data(settings_file))

print("\n=== 18. Handling a missing file ===")
missing = DATA / "does_not_exist.txt"
# Option 1: check first
if missing.exists():
    print(missing.read_text(encoding="utf-8"))
else:
    print("Option 1: file not found, using defaults")
# Option 2: try and catch the error (full details on Day 17)
try:
    with open(missing, encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError as error:
    print("Option 2: caught FileNotFoundError ->", error.strerror)

print("\nFiles now in sample_data:", sorted(p.name for p in DATA.iterdir()))
print("All examples finished.")

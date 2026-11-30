# Day 16 — File Handling: Text, CSV, JSON, pathlib and `with`

**Date:** Wednesday 16 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Open files with the right **mode** (`r`, `w`, `a`, `x`, `b`) and always use `encoding="utf-8"`
- Use the `with` statement so files are always closed
- Read files with `read()`, `readline()`, `readlines()` and by looping over lines
- Write and append text
- Work with paths the modern way using **`pathlib`**
- Read and write **CSV** files (`csv.reader`, `csv.writer`, `DictReader`, `DictWriter`)
- Read and write **JSON** (`dump`, `dumps`, `load`, `loads`)
- Handle a missing file without crashing

> All examples today write into a `sample_data/` folder next to the script, so they work no matter
> which folder you run them from.

---

## 1. Why files?

Until now, all data disappeared when the program ended (remember the Personal Manager on Day 14?).
Files let you **keep data** between runs, **share** data with other programs (Excel, websites) and
**process** large amounts of data (logs, reports).

**Analogy:** Variables are like a whiteboard — fast, but wiped when you leave the room. Files are
like a notebook — you can close it, come back tomorrow, and your notes are still there.

---

## 2. Opening a file: `open()` and modes

```python
file = open("notes.txt", "r", encoding="utf-8")
text = file.read()
file.close()          # you MUST close it
```

| Mode | Meaning | If the file exists | If it doesn't exist |
|---|---|---|---|
| `"r"` | **Read** (default) | Reads it | ❌ `FileNotFoundError` |
| `"w"` | **Write** | ⚠️ **Erases** it first | Creates it |
| `"a"` | **Append** | Adds to the end | Creates it |
| `"x"` | **Exclusive create** | ❌ `FileExistsError` | Creates it |
| `"r+"` | Read and write | Reads/writes | ❌ Error |

Add `b` for **binary** mode (`"rb"`, `"wb"`) — for images, PDFs, zip files. Binary mode reads
**bytes**, not text, and takes no `encoding`.

### Always use `encoding="utf-8"` for text

Windows may use a different default encoding (like `cp1252`). Then a file with `é`, `ñ`, `₹` or
emojis can fail with `UnicodeDecodeError` or save strange characters. Writing
`encoding="utf-8"` every time makes your code work the same on every computer.

---

## 3. The `with` statement

Forgetting `close()` can lose data (writes are buffered) or lock the file. The `with` statement
closes the file **automatically**, even if an error happens:

```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Hello file!\n")
# here the file is already closed
print(f.closed)      # True
```

**Analogy:** `with` is like a library desk that takes the book back from you automatically when you
leave — you can't forget to return it.

✅ **Always** use `with` for files. (On Day 22 you'll learn how to make your own `with` objects.)

---

## 4. Writing text

```python
with open("shopping.txt", "w", encoding="utf-8") as f:
    f.write("milk\n")              # write() does NOT add a newline - add \n yourself
    f.write("bread\n")
    f.writelines(["eggs\n", "rice\n"])   # writes each string (still no \n added)
    print("cheese", file=f)        # print() can write to a file and adds \n
```

`shopping.txt` now contains:
```
milk
bread
eggs
rice
cheese
```

### Appending

```python
with open("shopping.txt", "a", encoding="utf-8") as f:
    f.write("apples\n")            # added at the end, old content kept
```

Real-world: log files, diaries, "history" files — always append.

---

## 5. Reading text

### `read()` — the whole file as one string

```python
with open("shopping.txt", encoding="utf-8") as f:   # "r" is the default
    content = f.read()
print(content)
print(len(content.splitlines()))   # 6
```

### `readline()` — one line at a time

```python
with open("shopping.txt", encoding="utf-8") as f:
    first = f.readline()     # 'milk\n'
    second = f.readline()    # 'bread\n'
print(first.strip(), second.strip())   # milk bread
```

`readline()` returns `""` (empty string) at the end of the file.

### `readlines()` — a list of all lines

```python
with open("shopping.txt", encoding="utf-8") as f:
    lines = f.readlines()
print(lines)   # ['milk\n', 'bread\n', 'eggs\n', 'rice\n', 'cheese\n', 'apples\n']
```

### ✅ Best way: loop over the file

```python
with open("shopping.txt", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())
# 1 milk
# 2 bread
# ...
```

A file object is **lazy** like a generator (Day 13!): it reads one line at a time, so this works
even for a 10 GB log file. `read()` and `readlines()` load **everything** into memory.

> Lines end with `\n`. Use `.strip()` (or `.rstrip("\n")`) to remove it.

### The file cursor

A file remembers **where** you are. After `read()`, the cursor is at the end, so a second `read()`
returns `""`. Open the file again (or use `f.seek(0)`) to start over.

---

## 6. `pathlib` — modern paths

Paths are different on Windows (`C:\data\file.txt`) and Linux/macOS (`/home/ana/file.txt`).
`pathlib.Path` handles this for you.

```python
from pathlib import Path

here = Path(__file__).parent          # the folder of THIS script
data_dir = here / "sample_data"       # "/" joins paths (works on Windows too!)
file = data_dir / "notes.txt"

print(file.name)        # notes.txt
print(file.stem)        # notes
print(file.suffix)      # .txt
print(file.parent)      # ...\sample_data
print(file.exists())    # True / False
```

### Why `Path(__file__).parent`?

Relative paths like `"notes.txt"` are relative to the **current working directory** — the folder
your terminal is in — not the script's folder. If you run `python Day16_File_Handling\examples.py`
from another folder, `"notes.txt"` points somewhere else. `Path(__file__).parent` always means
"next to this script".

### Useful `Path` methods

```python
data_dir.mkdir(exist_ok=True)              # create folder (no error if it exists)
(data_dir / "deep" / "er").mkdir(parents=True, exist_ok=True)  # create nested folders

file.write_text("Hello\nWorld\n", encoding="utf-8")   # open + write + close in one line
print(file.read_text(encoding="utf-8"))               # open + read + close

file.is_file(), data_dir.is_dir()          # True True
file.stat().st_size                        # size in bytes

for p in data_dir.glob("*.txt"):           # all .txt files in the folder
    print(p.name)
for p in data_dir.rglob("*.csv"):          # recursive: also in sub-folders
    print(p)

with file.open("a", encoding="utf-8") as f:   # Path objects also have .open()
    f.write("more\n")

file.unlink(missing_ok=True)               # delete a file
file.with_suffix(".bak")                   # same path with a new extension
```

### `os` vs `pathlib`

| Task | `os` / `os.path` (old style) | `pathlib` (modern ✅) |
|---|---|---|
| Join | `os.path.join(a, "b.txt")` | `a / "b.txt"` |
| Exists | `os.path.exists(p)` | `p.exists()` |
| File name | `os.path.basename(p)` | `p.name` |
| Extension | `os.path.splitext(p)[1]` | `p.suffix` |
| Folder | `os.path.dirname(p)` | `p.parent` |
| Make folder | `os.makedirs(p, exist_ok=True)` | `p.mkdir(parents=True, exist_ok=True)` |
| List | `os.listdir(p)` | `p.iterdir()` / `p.glob("*")` |
| Read all | `open(p).read()` | `p.read_text()` |

You'll see `os.path` in older code, so recognise it — but prefer `pathlib` in new code.

---

## 7. CSV files

**CSV** = Comma-Separated Values. A simple table format that Excel, Google Sheets and databases
can open.

```
name,age,city
Ana,30,Lima
Bob,25,"New York, NY"
```

Don't split lines by `","` yourself — values can contain commas inside quotes! Use the `csv`
module.

> ⚠️ Always open CSV files with `newline=""`. Without it, on Windows you get **empty lines**
> between rows.

### Writing with `csv.writer`

```python
import csv

rows = [
    ["name", "age", "city"],
    ["Ana", 30, "Lima"],
    ["Bob", 25, "New York, NY"],
]
with open("people.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(rows)          # or writer.writerow(one_row)
```

### Reading with `csv.reader`

```python
with open("people.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)           # first row
    for row in reader:
        print(row)
# ['Ana', '30', 'Lima']
# ['Bob', '25', 'New York, NY']
```

⚠️ Everything read from a CSV is a **string**. Convert yourself: `int(row[1])`.

### `DictReader` and `DictWriter` — rows as dicts (recommended)

```python
products = [
    {"name": "Laptop", "price": 899.99, "stock": 5},
    {"name": "Mouse", "price": 19.5, "stock": 40},
]
with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "price", "stock"])
    writer.writeheader()
    writer.writerows(products)

with open("products.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"], float(row["price"]) * int(row["stock"]))
# Laptop 4499.95
# Mouse 780.0
```

`DictReader` uses the first line as keys, so you write `row["price"]` instead of `row[1]` — much
clearer, and it keeps working if someone adds a column.

---

## 8. JSON files

**JSON** (JavaScript Object Notation) is the most common format for saving structured data and for
web APIs. It looks almost exactly like Python dicts and lists.

| Python | JSON |
|---|---|
| `dict` | object `{}` |
| `list`, `tuple` | array `[]` |
| `str` | string (always `"double quotes"`) |
| `int`, `float` | number |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

### Four functions — remember the **s**

| Function | From → To |
|---|---|
| `json.dumps(obj)` | Python → JSON **s**tring |
| `json.loads(text)` | JSON **s**tring → Python |
| `json.dump(obj, f)` | Python → JSON **file** |
| `json.load(f)` | JSON **file** → Python |

```python
import json

data = {"name": "Ana", "skills": ["Python", "SQL"], "active": True, "manager": None}

text = json.dumps(data)
print(text)        # {"name": "Ana", "skills": ["Python", "SQL"], "active": true, "manager": null}

pretty = json.dumps(data, indent=2)   # nice formatting with 2-space indentation
back = json.loads(text)
print(back["skills"][0])              # Python

with open("profile.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)   # ensure_ascii=False keeps é, ñ, ₹ readable

with open("profile.json", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded == data)                 # True
```

### Save/load pattern (for your projects)

```python
def save_tasks(tasks, path):
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")

def load_tasks(path):
    if not path.exists():
        return []                     # first run: no file yet
    return json.loads(path.read_text(encoding="utf-8"))
```

Notes:
- JSON keys are **always strings**: `{1: "a"}` becomes `{"1": "a"}`.
- Tuples become lists. Sets can't be saved (convert to a list first).

---

## 9. Handling a missing file

Reading a file that doesn't exist crashes:

```
FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```

**Option 1 — check first:**
```python
path = Path("missing.txt")
if path.exists():
    print(path.read_text(encoding="utf-8"))
else:
    print("File not found, using defaults.")
```

**Option 2 — try it and catch the error** (the full story is tomorrow, Day 17):
```python
try:
    with open("missing.txt", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("File not found, using defaults.")
```

Option 2 is often preferred in Python, because the file could be deleted between your check and
your read.

---

## 10. Choosing a format

| Format | Good for | Not good for |
|---|---|---|
| `.txt` | Logs, notes, simple lists | Structured data |
| `.csv` | Tables (rows × columns), Excel | Nested data |
| `.json` | Nested data (dicts in lists), settings, APIs | Huge tables |
| Binary (`"rb"`) | Images, copying any file | Human reading |
| SQLite (Day 27) | Lots of data, searching | — |

---

## ⚠️ Common mistakes

**1. Using `"w"` when you meant `"a"`** — `"w"` erases the file immediately!
```python
open("log.txt", "w")   # ❌ old log is gone
open("log.txt", "a")   # ✅ add to the end
```

**2. Forgetting `encoding="utf-8"`** — works on your PC, fails with `UnicodeDecodeError` elsewhere.

**3. Forgetting `\n` with `write()`**
```python
f.write("line1"); f.write("line2")     # ❌ line1line2
f.write("line1\n"); f.write("line2\n") # ✅
```

**4. Relative paths that depend on the terminal folder**
```python
open("data.csv")                                 # ❌ depends on where you ran python
open(Path(__file__).parent / "data.csv")         # ✅ always next to the script
```

**5. CSV without `newline=""`** — blank lines between rows on Windows.

**6. Forgetting CSV values are strings**
```python
total += row["price"]          # ❌ TypeError: can't add str
total += float(row["price"])   # ✅
```

**7. Mixing up `dump`/`dumps` and `load`/`loads`**
```python
json.load(text)       # ❌ load expects a FILE
json.loads(text)      # ✅ s = string
```

**8. Backslashes in Windows paths**
```python
"C:\new\test.txt"     # ❌ \n and \t are newline and tab!
r"C:\new\test.txt"    # ✅ raw string
Path("C:/new/test.txt")  # ✅ forward slashes also work on Windows
```

---

## 📋 Cheat sheet

```python
from pathlib import Path
import csv, json

DATA = Path(__file__).parent / "sample_data"
DATA.mkdir(exist_ok=True)

# Text
with open(DATA / "a.txt", "w", encoding="utf-8") as f: f.write("hi\n")
with open(DATA / "a.txt", "a", encoding="utf-8") as f: f.write("more\n")
with open(DATA / "a.txt", encoding="utf-8") as f:
    for line in f: print(line.strip())
(DATA / "b.txt").write_text("x", encoding="utf-8")
(DATA / "b.txt").read_text(encoding="utf-8")

# Paths
p.exists(); p.is_file(); p.is_dir(); p.name; p.stem; p.suffix; p.parent
p.mkdir(parents=True, exist_ok=True); p.glob("*.txt"); p.unlink(missing_ok=True)

# CSV
with open(p, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=[...]); w.writeheader(); w.writerows(rows)
with open(p, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

# JSON
s = json.dumps(obj, indent=2); obj = json.loads(s)
with open(p, "w", encoding="utf-8") as f: json.dump(obj, f, indent=2)
with open(p, encoding="utf-8") as f: obj = json.load(f)
```

---

## 💼 Interview questions

**Q1. Why should you use `with` to open files?**
It closes the file automatically when the block ends, even if an exception happens. This prevents
lost writes, locked files and resource leaks.

**Q2. What is the difference between `"w"`, `"a"` and `"x"` modes?**
`"w"` creates or **overwrites** the file. `"a"` creates or **appends** to the end. `"x"` creates a new
file and fails with `FileExistsError` if it already exists.

**Q3. How do you read a very large file without running out of memory?**
Loop over the file object (`for line in f:`); it reads one line at a time. Avoid `read()` and
`readlines()`, which load the whole file.

**Q4. What is the difference between `json.dump` and `json.dumps`?**
`dumps` returns a JSON **string**; `dump` writes JSON directly to a **file object**. Same for
`loads` (from a string) and `load` (from a file).

**Q5. Why use the `csv` module instead of `line.split(",")`?**
CSV values can contain commas, quotes and newlines inside quoted fields. The `csv` module handles
these rules correctly; `split` does not.

**Q6. What advantages does `pathlib` have over `os.path`?**
Paths are objects with methods and properties (`.name`, `.suffix`, `.exists()`, `.read_text()`), you
join with `/`, and the same code works on Windows, macOS and Linux. The code is shorter and easier to read.

---

## ✅ Checklist before moving on

- [ ] I know the modes `r`, `w`, `a`, `x`, `b` and that `w` erases the file
- [ ] I always write `encoding="utf-8"` for text files
- [ ] I always use `with` to open files
- [ ] I can read a file in 4 ways and know which is best for big files
- [ ] I can use `Path(__file__).parent`, `/`, `mkdir`, `exists`, `glob`, `read_text`, `write_text`
- [ ] I can read and write CSV with `DictReader` and `DictWriter` (with `newline=""`)
- [ ] I can save and load JSON with `indent=2`
- [ ] I can handle a missing file without crashing
- [ ] Bonus: I added save/load (JSON) to my Day 14 Personal Manager

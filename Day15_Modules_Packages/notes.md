# Day 15 — Modules, Packages, pip, Virtual Environments and the Standard Library

**Date:** Tuesday 15 Dec 2026 · **Time:** ~2.5 hours

## 🎯 Today's goals

- Use the three import styles: `import x`, `from x import y`, `import x as z`
- Create your **own module** and import it from another file
- Understand `if __name__ == "__main__":`
- Build a **package** (a folder with `__init__.py`)
- Know **how Python finds modules** (`sys.path`)
- Use `pip` to install, list and freeze packages, and understand `requirements.txt`
- Create and activate a **virtual environment** on Windows
- Take a tour of useful standard library modules: `os`, `sys`, `random`, `math`, `statistics`,
  `datetime`, `collections`, `time`, `platform`

Files for today:
```
Day15_Modules_Packages/
├── notes.md
├── examples.py        ← imports from my_utils
├── exercises.py
├── solutions.py
└── my_utils/          ← a small example package
    ├── __init__.py
    ├── text_tools.py
    └── math_tools.py
```

---

## 1. What is a module?

A **module** is simply a `.py` file. Any Python file you write is a module, and other files can
**import** it to use its functions, variables and classes.

**Analogy:** Think of a toolbox. You don't put every tool in your pocket. You keep tools in
labelled boxes (modules), and you open a box (import) when you need a tool from it. A **package**
is a cupboard full of labelled boxes.

Why use modules?
- **Organise** code: one file for text tools, one for math tools, one for the menu…
- **Reuse** code in many programs without copy-paste
- **Use other people's code**: Python comes with 200+ modules (the *standard library*), and
  hundreds of thousands more are available through `pip`

---

## 2. Import styles

### a) `import module`

```python
import math
print(math.sqrt(16))     # 4.0
print(math.pi)           # 3.141592653589793
```

You always write `module.name`. It's very clear where each name comes from. **Most recommended.**

### b) `from module import name`

```python
from math import sqrt, pi
print(sqrt(16))          # 4.0
print(pi)                # 3.141592653589793
```

Shorter, but now a reader can't see at once that `sqrt` came from `math`.

### c) `import module as alias` / `from module import name as alias`

```python
import statistics as stats
print(stats.mean([1, 2, 3]))      # 2

from datetime import datetime as dt
print(dt.now().year)              # 2026
```

Aliases are used for long names or by convention (on Day 28 you'll see `import pandas as pd`).

### d) `from module import *` — avoid it

```python
from math import *       # imports EVERYTHING
```

❌ You can't see where names come from, and it can silently overwrite your own variables
(e.g. if you had a variable called `e` or `pow`). Don't use it in real code.

### Where to put imports

Put all imports **at the top of the file**, usually in this order:
1. Standard library (`import os`, `import sys`)
2. Third-party packages (`import requests`)
3. Your own modules (`from my_utils import slugify`)

---

## 3. Creating your own module

Create a file `greetings.py`:

```python
# greetings.py
DEFAULT_NAME = "friend"

def hello(name=DEFAULT_NAME):
    return f"Hello, {name}!"

def goodbye(name=DEFAULT_NAME):
    return f"Goodbye, {name}!"
```

In another file **in the same folder**:

```python
# main.py
import greetings

print(greetings.hello("Ana"))       # Hello, Ana!
print(greetings.DEFAULT_NAME)       # friend

from greetings import goodbye
print(goodbye())                    # Goodbye, friend!
```

Rules:
- The module name is the file name **without** `.py`.
- Use lowercase names with underscores: `text_tools.py`, not `Text Tools.py`.
- ⚠️ **Never** name your file like a standard module (`random.py`, `math.py`, `csv.py`). Python
  would import *your* file instead of the real one, and things break in strange ways.

A module's code runs **once**, the first time it is imported. Importing it again just reuses it.

---

## 4. `if __name__ == "__main__":`

Every module has a special variable `__name__`:

| How the file is used | Value of `__name__` |
|---|---|
| Run directly: `python text_tools.py` | `"__main__"` |
| Imported: `import text_tools` | `"text_tools"` (the module name) |

So this block runs **only when you run the file directly**, not when it's imported:

```python
def slugify(text):
    ...

if __name__ == "__main__":
    # Quick tests / demo - not run on import
    print(slugify("Hello World"))
```

**Why is this useful?** You can put tests or a demo in a module without them running every time
someone imports it. It's also the standard way to start a program:

```python
def main():
    ...

if __name__ == "__main__":
    main()
```

You saw this at the bottom of `personal_manager.py` yesterday!

---

## 5. Packages and `__init__.py`

A **package** is a **folder** of modules with an `__init__.py` file inside.

```
my_utils/
├── __init__.py      ← runs when the package is imported
├── text_tools.py
└── math_tools.py
```

Ways to import from it:

```python
import my_utils.text_tools
print(my_utils.text_tools.slugify("Hi There"))    # hi-there

from my_utils import math_tools
print(math_tools.average(2, 4, 9))                # 5.0

from my_utils.text_tools import is_palindrome
print(is_palindrome("Racecar"))                   # True
```

### What goes in `__init__.py`?

It can be **empty** — that's fine. But it can also make imports shorter. Our `__init__.py` has:

```python
from .text_tools import slugify, word_count, is_palindrome
from .math_tools import average, clamp, is_prime
__version__ = "1.0.0"
```

The dot in `.text_tools` means "from **this** package" (a *relative import*). Now users can write:

```python
from my_utils import slugify, average
import my_utils
print(my_utils.__version__)    # 1.0.0
```

(Since Python 3.3 a folder without `__init__.py` can also be imported — a "namespace package" —
but always add `__init__.py` to your own packages. It's clearer.)

---

## 6. How Python finds modules — `sys.path`

When you write `import something`, Python searches these places **in order** and uses the first
match:

1. **Built-in modules** (like `sys`, compiled into Python)
2. The **folder of the script you are running**
3. Folders in the `PYTHONPATH` environment variable (if set)
4. The **standard library** folder
5. **site-packages** — where `pip` installs packages

The list of folders is in `sys.path`:

```python
import sys
for folder in sys.path:
    print(folder)
# c:\python\30-days-python\Day15_Modules_Packages   ← script folder first
# C:\...\Python314\python314.zip
# C:\...\Python314\Lib
# C:\...\Python314\Lib\site-packages
```

If Python can't find the module you get:
```
ModuleNotFoundError: No module named 'my_utils'
```
Usually it means: you are running the script from a different folder, there's a typo, or the
package isn't installed in **this** Python / virtual environment.

You can see where a module came from:
```python
import random
print(random.__file__)    # C:\...\Python314\Lib\random.py
```

> 💡 After importing your own modules you may see a `__pycache__` folder. It contains compiled
> bytecode (`.pyc`) so the next import is faster. It's safe to delete; Python recreates it.

---

## 7. pip — the package installer

The standard library is big, but the Python community has made **hundreds of thousands** of
extra packages, hosted on **PyPI** (pypi.org). `pip` downloads and installs them.

> On Windows, use `python -m pip ...` instead of `pip ...`. It guarantees you use the pip that
> belongs to the `python` you're running.

| Command | What it does |
|---|---|
| `python -m pip --version` | Show pip version and which Python it belongs to |
| `python -m pip install requests` | Install the latest version |
| `python -m pip install requests==2.32.3` | Install an exact version |
| `python -m pip install --upgrade requests` | Upgrade to the newest version |
| `python -m pip uninstall requests` | Remove a package |
| `python -m pip list` | Show installed packages |
| `python -m pip show requests` | Details about one package |
| `python -m pip freeze` | Installed packages in `name==version` format |
| `python -m pip freeze > requirements.txt` | Save that list to a file |
| `python -m pip install -r requirements.txt` | Install everything in the file |

### requirements.txt

A plain text file listing the packages a project needs, so anyone can recreate the setup:

```
requests==2.32.3
pandas==2.2.3
matplotlib>=3.9
```

- `==` exact version (most reproducible)
- `>=` this version or newer

**Workflow:** you develop a project → `pip freeze > requirements.txt` → you share the project →
your teammate runs `pip install -r requirements.txt` → same packages, same versions.

(Today we only **read** about pip. You'll install real packages on Day 24, 26 and 28.)

---

## 8. Virtual environments (venv)

**Problem:** Project A needs `pandas 1.5`, project B needs `pandas 2.2`. If you install packages
into your main Python, they fight.

**Solution:** a **virtual environment** — a private folder with its own Python and its own
installed packages, one per project.

**Analogy:** Each project gets its own kitchen. What you put in one kitchen's fridge doesn't
appear in another kitchen.

### Create one

Inside your project folder:

```powershell
python -m venv .venv
```

This creates a folder `.venv/` (the name is your choice; `.venv` is the common convention).

### Activate it

| Shell | Command |
|---|---|
| **PowerShell** | `.venv\Scripts\Activate.ps1` |
| **cmd.exe** | `.venv\Scripts\activate.bat` |
| macOS / Linux | `source .venv/bin/activate` |

After activation, your prompt shows `(.venv)`:

```
(.venv) PS C:\python\my_project>
```

Now `python` and `pip` use the environment, and packages install **only** there.

> ⚠️ **PowerShell error "running scripts is disabled on this system"?** Run this once (it allows
> local scripts for your user only):
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

### Use it and leave it

```powershell
(.venv) PS> python -m pip install requests
(.venv) PS> python -m pip freeze > requirements.txt
(.venv) PS> deactivate
```

### Good habits

- One venv per project, created **inside** the project folder.
- **Never** put the `.venv` folder in Git or send it to others — share `requirements.txt` instead.
- If a venv breaks, just delete the folder and create it again.
- In VS Code: `Ctrl+Shift+P` → "Python: Select Interpreter" → choose the `.venv` one.

Check which Python is active:
```python
import sys
print(sys.prefix)        # path of the venv if one is active
print(sys.executable)    # the python.exe being used
```

---

## 9. Standard library tour

"Batteries included": these modules come with Python. No install needed.

### `os` — talk to the operating system

```python
import os
print(os.getcwd())                       # current working folder
print(os.listdir("."))                   # files in a folder
print(os.path.join("data", "file.txt"))  # data\file.txt  (correct slash for your OS)
print(os.path.exists("notes.md"))        # True / False
print(os.environ.get("USERNAME"))        # an environment variable
```

(Tomorrow you'll learn `pathlib`, the modern way to work with paths.)

### `sys` — about Python itself

```python
import sys
print(sys.version)        # 3.14.0 (...)
print(sys.platform)       # win32
print(sys.argv)           # command-line arguments: ['examples.py', ...]
# sys.exit(0)             # stop the program
```

### `random` — random numbers and choices

```python
import random
random.seed(42)                       # same "random" numbers every run (good for tests)
print(random.randint(1, 6))           # dice roll 1..6
print(random.choice(["red", "blue"])) # one random item
cards = [1, 2, 3, 4, 5]
random.shuffle(cards)                 # shuffles IN PLACE
print(random.sample(range(1, 50), 6)) # 6 unique numbers (lottery)
print(random.random())                # float 0.0 <= x < 1.0
```

⚠️ `random` is **not** safe for passwords or tokens. Use the `secrets` module for those.

### `math`

```python
import math
print(math.sqrt(81), math.ceil(2.1), math.floor(2.9))  # 9.0 3 2
print(math.factorial(5), math.gcd(12, 18))             # 120 6
print(math.isclose(0.1 + 0.2, 0.3))                    # True
```

### `statistics`

```python
import statistics as st
data = [2, 4, 4, 4, 5, 5, 7, 9]
print(st.mean(data))      # 5
print(st.median(data))    # 4.5
print(st.mode(data))      # 4
print(st.stdev(data))     # 2.138...
```

### `datetime` (brief — more on Day 25)

```python
from datetime import date, datetime, timedelta
today = date.today()
print(today)                                # 2026-12-15
print(today + timedelta(days=7))            # one week later
now = datetime.now()
print(now.strftime("%d/%m/%Y %H:%M"))       # 15/12/2026 18:30
```

### `collections` — extra data structures

```python
from collections import Counter, defaultdict, namedtuple, deque

votes = ["cat", "dog", "cat", "bird", "cat"]
c = Counter(votes)
print(c)                      # Counter({'cat': 3, 'dog': 1, 'bird': 1})
print(c.most_common(1))       # [('cat', 3)]

groups = defaultdict(list)    # missing keys start as []
for word in ["apple", "avocado", "banana"]:
    groups[word[0]].append(word)
print(dict(groups))           # {'a': ['apple', 'avocado'], 'b': ['banana']}

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y)               # 3 4

queue = deque([1, 2, 3])
queue.appendleft(0)           # fast add at the front
print(queue)                  # deque([0, 1, 2, 3])
```

### `time`

```python
import time
start = time.perf_counter()
time.sleep(0.1)                               # pause 0.1 seconds
print(f"{time.perf_counter() - start:.2f}s")  # 0.10s  - measure how long code takes
print(time.time())                            # seconds since 1 Jan 1970
```

### `platform`

```python
import platform
print(platform.system())          # Windows
print(platform.release())         # 11
print(platform.python_version())  # 3.14.0
```

### More modules worth knowing

| Module | Use | Day |
|---|---|---|
| `pathlib` | Paths and files | 16 |
| `csv`, `json` | Data files | 16 |
| `logging` | Log messages | 17 |
| `re` | Regular expressions | 25 |
| `itertools`, `functools` | Iteration and function tools | 23 |
| `sqlite3` | Database | 27 |
| `secrets` | Secure random tokens | — |
| `shutil` | Copy/move folders | — |

Explore: in the REPL type `help("modules")` or `import math; help(math)` or `dir(math)`.

---

## ⚠️ Common mistakes

**1. Naming your file like a standard module**
```
random.py  ❌  → "import random" loads YOUR file → AttributeError: module 'random' has no attribute 'randint'
dice_game.py ✅
```

**2. Running the script from the wrong folder** — `ModuleNotFoundError: No module named 'my_utils'`.
`cd` into the project folder, or run with the full path (the script's folder is added to `sys.path`).

**3. Using `pip` that belongs to a different Python**
```
pip install requests          ❌ might install into another Python
python -m pip install requests ✅
```

**4. Forgetting to activate the venv** — you install a package, then `import` fails because you run
a different Python. Check for `(.venv)` in the prompt.

**5. Including `.py` in the import**
```python
import text_tools.py   ❌
import text_tools      ✅
```

**6. Code that runs on import** — test code at the bottom of a module runs every time someone imports
it. Put it under `if __name__ == "__main__":`.

**7. `from module import *`** — hides where names come from and can overwrite your variables.

---

## 📋 Cheat sheet

```python
import math                       # use: math.sqrt(4)
from math import sqrt, pi         # use: sqrt(4)
import statistics as st           # use: st.mean(...)
from my_utils.text_tools import slugify
from my_utils import average      # works thanks to __init__.py

if __name__ == "__main__":        # only when run directly
    main()

import sys; print(sys.path)       # where Python searches
print(module.__file__)            # where a module lives
dir(module); help(module)         # explore
```

```powershell
python -m venv .venv                       # create venv
.venv\Scripts\Activate.ps1                 # activate (PowerShell)
.venv\Scripts\activate.bat                 # activate (cmd)
deactivate                                 # leave
python -m pip install package              # install
python -m pip list                         # list
python -m pip freeze > requirements.txt    # save
python -m pip install -r requirements.txt  # restore
```

---

## 💼 Interview questions

**Q1. What is the difference between a module and a package?**
A module is a single `.py` file. A package is a folder that contains modules (and usually an
`__init__.py`), and can contain sub-packages.

**Q2. What does `if __name__ == "__main__":` do?**
`__name__` is `"__main__"` only when the file is run directly. The block lets a file work both as a
runnable script and as an importable module without running its script code on import.

**Q3. How does Python find a module when you import it?**
It checks built-in modules, then each folder in `sys.path` in order: the script's folder,
`PYTHONPATH`, the standard library, and `site-packages`. The first match wins.

**Q4. Why use virtual environments?**
To give each project its own isolated set of packages and versions, so projects don't conflict and
the setup can be reproduced exactly with a `requirements.txt`.

**Q5. What is `requirements.txt` and how do you create and use it?**
A text file listing a project's dependencies with versions. Create it with
`python -m pip freeze > requirements.txt`; install from it with
`python -m pip install -r requirements.txt`.

**Q6. What's the purpose of `__init__.py`?**
It marks a folder as a regular package and runs when the package is first imported. It can be
empty or can import names from sub-modules to make them available at the package level and set
package data like `__version__` or `__all__`.

---

## ✅ Checklist before moving on

- [ ] I can use `import x`, `from x import y`, and `import x as z`
- [ ] I created my own module and imported it from another file
- [ ] I can explain `if __name__ == "__main__":`
- [ ] I understand the `my_utils` package and its `__init__.py`
- [ ] I printed `sys.path` and understand `ModuleNotFoundError`
- [ ] I know the pip commands and what `requirements.txt` is for
- [ ] I know how to create and activate a venv in PowerShell and cmd
- [ ] I tried at least 5 standard library modules from the tour

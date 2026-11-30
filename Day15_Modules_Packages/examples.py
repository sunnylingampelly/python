"""
Day 15 - Modules, Packages and the Standard Library
Run from anywhere: python examples.py
This file uses the small package in the my_utils/ folder next to it.

Note: in real programs ALL imports go at the top of the file. Here we
import inside each section so you can see each import next to its use.
"""

print("\n=== 1. Import styles ===")
import math                       # style a: import the whole module
print("math.sqrt(16) =", math.sqrt(16))

from math import pi, floor        # style b: import only some names
print("pi =", round(pi, 4), "| floor(2.9) =", floor(2.9))

import statistics as st           # style c: give the module a short alias
print("st.mean([1, 2, 3]) =", st.mean([1, 2, 3]))

from datetime import date as d    # alias for a single name
print("Type of d.today():", type(d.today()).__name__)

print("\n=== 2. Using our own package (my_utils) ===")
import my_utils.text_tools                     # full dotted path
print(my_utils.text_tools.slugify("Hello World, Python!"))

from my_utils import math_tools                # a module from the package
print("average(2, 4, 9) =", math_tools.average(2, 4, 9))
print("clamp(15, 0, 10) =", math_tools.clamp(15, 0, 10))
print("Module constant PI_ROUGH =", math_tools.PI_ROUGH)

from my_utils.text_tools import is_palindrome  # one function
print("is_palindrome('Never odd or even') =", is_palindrome("Never odd or even"))

# Short imports - possible because __init__.py imports these names
from my_utils import slugify, word_count, is_prime
print("slugify:", slugify("Day 15: Modules & Packages"))
print("word_count:", word_count("the cat and the hat"))
print("primes < 30:", [n for n in range(30) if is_prime(n)])

import my_utils
print("Package version:", my_utils.__version__)
print("Package __all__:", my_utils.__all__)

print("\n=== 3. __name__ ===")
print("In this file, __name__ =", repr(__name__))
print("In text_tools, __name__ =", repr(my_utils.text_tools.__name__))
print("The test code at the bottom of text_tools.py did NOT run on import.")

print("\n=== 4. Where modules come from (sys.path) ===")
import sys
print("Python searches these folders (first 3 shown):")
for folder in sys.path[:3]:
    print("   ", folder)
print("my_utils is at:", my_utils.__file__)
print("statistics is at:", st.__file__)
print("sys is built into Python:", "sys" in sys.builtin_module_names)

# A missing module raises ModuleNotFoundError (Day 17 explains try/except)
try:
    import this_module_does_not_exist
except ModuleNotFoundError as error:
    print("Error example:", error)

print("\n=== 5. pip and venv (information only) ===")
# We don't run pip here. These attributes tell you WHICH Python is running:
print("Python executable:", sys.executable)
in_venv = sys.prefix != sys.base_prefix
print("Running inside a virtual environment?", in_venv)

print("\n=== 6. os - the operating system ===")
import os
print("Current folder:", os.getcwd())
here = os.path.dirname(os.path.abspath(__file__))
print("This script's folder:", here)
print("Files here:", sorted(f for f in os.listdir(here) if not f.startswith("__")))
print("Joined path:", os.path.join("data", "reports", "file.txt"))
print("notes.md exists?", os.path.exists(os.path.join(here, "notes.md")))
print("USERNAME set?", os.environ.get("USERNAME") is not None)

print("\n=== 7. sys - about Python ===")
print("Version:", sys.version.split()[0])
print("Platform:", sys.platform)
print("Arguments:", [os.path.basename(a) for a in sys.argv])

print("\n=== 8. random ===")
import random
random.seed(42)      # fixed seed = same results every run (nice for learning/testing)
print("Dice roll:", random.randint(1, 6))
print("Choice:", random.choice(["rock", "paper", "scissors"]))
cards = ["A", "K", "Q", "J", "10"]
random.shuffle(cards)
print("Shuffled:", cards)
print("Lottery:", sorted(random.sample(range(1, 50), 6)))
print("Float:", round(random.random(), 3))

print("\n=== 9. math and statistics ===")
print("ceil(2.1) =", math.ceil(2.1), "| factorial(5) =", math.factorial(5))
print("gcd(12, 18) =", math.gcd(12, 18))
print("0.1 + 0.2 == 0.3?", 0.1 + 0.2 == 0.3, "| isclose:", math.isclose(0.1 + 0.2, 0.3))
data = [2, 4, 4, 4, 5, 5, 7, 9]
print("data:", data)
print("mean:", st.mean(data), "| median:", st.median(data), "| mode:", st.mode(data))
print("stdev:", round(st.stdev(data), 3))

print("\n=== 10. datetime (brief) ===")
from datetime import date, datetime, timedelta
course_start = date(2026, 12, 1)
print("Course start:", course_start)
print("Day 15 date:", course_start + timedelta(days=14))
print("Weekday of start:", course_start.strftime("%A"))
print("Now formatted:", type(datetime.now().strftime("%d/%m/%Y %H:%M")).__name__, "(a string)")

print("\n=== 11. collections ===")
from collections import Counter, defaultdict, namedtuple, deque
votes = ["cat", "dog", "cat", "bird", "cat", "dog"]
counts = Counter(votes)
print("Counter:", counts)
print("Most common:", counts.most_common(1))

groups = defaultdict(list)
for word in ["apple", "avocado", "banana", "blueberry", "cherry"]:
    groups[word[0]].append(word)
print("defaultdict:", dict(groups))

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print("namedtuple:", p, "| p.x =", p.x, "| distance:", math.hypot(p.x, p.y))

queue = deque(["b", "c"])
queue.appendleft("a")
queue.append("d")
print("deque:", list(queue), "| popleft:", queue.popleft())

print("\n=== 12. time ===")
import time
start = time.perf_counter()
time.sleep(0.1)
total = sum(n * n for n in range(100_000))
elapsed = time.perf_counter() - start
print(f"Slept 0.1s and summed squares in about {elapsed:.1f}s")
print("Seconds since 1970 > 1.7 billion?", time.time() > 1_700_000_000)

print("\n=== 13. platform ===")
import platform
print("System:", platform.system())
print("Python version:", platform.python_version())
print("Machine:", platform.machine())

print("\nAll examples finished.")

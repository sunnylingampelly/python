"""
Day 15 - Solutions: Modules, Packages and the Standard Library
Run: python solutions.py
"""

# Exercise 1 - import the whole module, use module.name
print("\n--- Exercise 1 ---")
import math
print(math.sqrt(144))
print(round(math.pi, 2))

# Exercise 2 - import only some names
print("\n--- Exercise 2 ---")
from statistics import mean, median
marks = [70, 85, 90, 55, 85]
print("mean:", mean(marks))
print("median:", median(marks))

# Exercise 3 - alias
print("\n--- Exercise 3 ---")
import platform as pf
print("Python", pf.python_version())

# Exercise 4 - import from our own package (thanks to __init__.py)
print("\n--- Exercise 4 ---")
from my_utils import slugify
title = "My First Blog Post!!"
print(slugify(title))

# Exercise 5 - import a module from the package
print("\n--- Exercise 5 ---")
from my_utils import math_tools
print(math_tools.average(10, 20, 30, 45))
print([n for n in range(50, 71) if math_tools.is_prime(n)])

# Exercise 6 - random with a seed gives repeatable results
print("\n--- Exercise 6 ---")
import random
random.seed(7)
rolls = [random.randint(1, 6) for _ in range(10)]
print("rolls:", rolls)
print("sixes:", rolls.count(6))

# Exercise 7 - Counter.most_common
print("\n--- Exercise 7 ---")
from collections import Counter
text = "red blue red green blue red yellow blue red"
print(Counter(text.split()).most_common(2))

# Exercise 8 - defaultdict(list): missing keys start as an empty list
print("\n--- Exercise 8 ---")
from collections import defaultdict
students = [("Ana", "A"), ("Bob", "B"), ("Chen", "A"), ("Dia", "C"), ("Eli", "B")]
by_grade = defaultdict(list)
for name, grade in students:
    by_grade[grade].append(name)
print(dict(by_grade))

# Exercise 9 - date + timedelta
print("\n--- Exercise 9 ---")
from datetime import date, timedelta
start = date(2026, 12, 1)
last_day = start + timedelta(days=29)   # Day 1 + 29 days = Day 30
print(last_day, last_day.strftime("%A"))

# Exercise 10 - os and sys
print("\n--- Exercise 10 ---")
import os
import sys
here = os.path.dirname(os.path.abspath(__file__))
utils_folder = os.path.join(here, "my_utils")
print("my_utils exists:", os.path.exists(utils_folder))
py_files = [f for f in os.listdir(utils_folder) if f.endswith(".py")]
print(".py files in my_utils:", len(py_files))
# sys.path[0] is the folder of the script that was run
print("script folder first in sys.path:",
      os.path.normcase(sys.path[0]) == os.path.normcase(here))

# Exercise 11 - timing with perf_counter
print("\n--- Exercise 11 ---")
import time
start_time = time.perf_counter()
total_list = sum([n * n for n in range(1_000_000)])
list_time = time.perf_counter() - start_time

start_time = time.perf_counter()
total_gen = sum(n * n for n in range(1_000_000))
gen_time = time.perf_counter() - start_time

print("Same result:", total_list == total_gen)
print(f"list: {list_time:.3f}s")
print(f"generator: {gen_time:.3f}s")
# Speeds are similar; the generator's big win is MEMORY, not speed.

# Exercise 12 - random codes from the string module
print("\n--- Exercise 12 ---")
import string
random.seed(1)
alphabet = string.ascii_letters + string.digits
codes = ["".join(random.choice(alphabet) for _ in range(8)) for _ in range(3)]
print(codes)
print("All length 8:", all(len(c) == 8 for c in codes))

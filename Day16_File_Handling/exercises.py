"""
Day 16 - Exercises: File Handling
Write your answer under each "# Your code here".
Use the DATA folder below for every file you create, so your files
always land in sample_data/ next to this script.
"""

import csv
import json
from pathlib import Path

DATA = Path(__file__).parent / "sample_data"
DATA.mkdir(exist_ok=True)

print("Day 16 exercises - fill in the code below.")

# ---------------------------------------------------------------
# Exercise 1 (Easy)
# Write the three lines "Monday", "Tuesday", "Wednesday" into
# DATA / "days.txt" (mode "w", encoding="utf-8"), one per line.
# Then read the whole file with read() and print it.
# Expected output:
# Monday
# Tuesday
# Wednesday
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 2 (Easy)
# Append "Thursday" to days.txt (mode "a"). Then read the file with
# readlines() and print how many lines it has and the last line
# (without the "\n").
# Expected output:
# 4 lines
# Last: Thursday
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 3 (Easy)
# Using pathlib only (write_text / read_text), save the text
# "Hello, pathlib!" to DATA / "hello.txt", read it back and print it.
# Also print the file's name, stem and suffix.
# Expected output:
# Hello, pathlib!
# hello.txt hello .txt
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 4 (Medium)
# Loop over days.txt LINE BY LINE (for line in f) and print each
# day with its line number and its length.
# Expected output:
# 1. Monday (6)
# 2. Tuesday (7)
# 3. Wednesday (9)
# 4. Thursday (8)
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 5 (Medium)
# Create a sub-folder DATA / "notes" (no error if it exists) and
# write 3 files in it: a.txt, b.txt, c.md (any content).
# Then use glob to print the sorted names of only the .txt files.
# Expected output:
# ['a.txt', 'b.txt']
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 6 (Medium)
# Write this list of rows to DATA / "scores.csv" with csv.writer
# (remember newline=""). Then read it back with csv.reader, skip the
# header, and print the average score with 1 decimal.
score_rows = [["name", "score"], ["Ana", 88], ["Bob", 72], ["Chen", 95]]
# Expected output:
# Average: 85.0
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 7 (Medium)
# Write the list of dicts below to DATA / "inventory.csv" using
# csv.DictWriter. Read it back with csv.DictReader and print the
# items whose quantity is below 10 (remember: values are strings!).
inventory = [
    {"item": "pens", "qty": 120},
    {"item": "notebooks", "qty": 8},
    {"item": "staplers", "qty": 3},
    {"item": "folders", "qty": 45},
]
# Expected output:
# Low stock: ['notebooks', 'staplers']
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 8 (Medium)
# Convert this dict to a JSON string with json.dumps (indent=2) and
# print it. Then turn the string back into a dict with json.loads
# and print the second hobby.
person = {"name": "Ravi", "age": 28, "hobbies": ["chess", "cricket"], "married": False}
# Expected output:
# {
#   "name": "Ravi",
#   "age": 28,
#   "hobbies": [
#     "chess",
#     "cricket"
#   ],
#   "married": false
# }
# cricket
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 9 (Medium)
# Save `person` (from Exercise 8) to DATA / "person.json" with
# json.dump. Load it again with json.load, change age to 29, add
# "city": "Pune", save it again, then load and print it.
# Expected output:
# {'name': 'Ravi', 'age': 29, 'hobbies': ['chess', 'cricket'], 'married': False, 'city': 'Pune'}
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 10 (Hard)
# Write a function read_or_default(path, default) that returns the
# text of the file, or `default` if the file does not exist.
# Test it with days.txt (print the first line) and with a missing
# file (print the default).
# Expected output:
# Monday
# (no file)
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 11 (Hard - mini challenge)
# Log analyser. First, write this log text to DATA / "app.log":
log_text = """2026-12-16 09:00:01 INFO Server started
2026-12-16 09:05:12 WARNING Disk space low
2026-12-16 09:07:45 ERROR Database connection failed
2026-12-16 09:08:00 INFO Retrying connection
2026-12-16 09:08:05 ERROR Database connection failed
2026-12-16 09:10:00 INFO Connection restored
"""
# Then read the file LINE BY LINE and:
#  a) count how many lines there are of each level (INFO/WARNING/ERROR)
#  b) write only the ERROR lines to DATA / "errors.log"
#  c) print the counts dict and the number of lines in errors.log
# Expected output:
# {'INFO': 3, 'WARNING': 1, 'ERROR': 2}
# errors.log has 2 lines
# ---------------------------------------------------------------
# Your code here


# ---------------------------------------------------------------
# Exercise 12 (Hard - mini challenge)
# CSV -> JSON converter. Read DATA / "inventory.csv" (from Ex. 7)
# with DictReader, convert "qty" to int, add a field
# "reorder": True if qty < 10 else False, and save the list as
# DATA / "inventory.json" (indent=2). Load the JSON and print the
# total quantity and the names to reorder.
# Expected output:
# Total qty: 176
# Reorder: ['notebooks', 'staplers']
# ---------------------------------------------------------------
# Your code here

"""
Day 22 - Exercises: Decorators and Context Managers
Write your code under each "# Your code here".
This file runs without errors as it is. Run:  python exercises.py
"""

import functools  # you will need these
import time
from contextlib import contextmanager, suppress


# ------------------------------------------------------------------
# Exercise 1 🟢 Easy - Your first decorator
# Write a decorator `stars` that prints "*****" before AND after the
# decorated function runs. Use the template with functools.wraps.
#   @stars
#   def hello(): print("Hello")
#   hello()
# Expected output:
#   *****
#   Hello
#   *****
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 2 🟢 Easy - Keep the return value
# Write a decorator `double_result` that multiplies the return value of
# the function by 2.
#   @double_result
#   def add(a, b): return a + b
#   print(add(3, 4)); print(add.__name__)
# Expected output:
#   14
#   add
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 3 🟢 Easy - Uppercase decorator
# Write `uppercase` that turns the returned string into UPPER CASE.
#   @uppercase
#   def greet(name): return f"hello {name}"
#   print(greet("ana"))
# Expected output:
#   HELLO ANA
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 4 🟡 Medium - Call counter
# Write a decorator `count_calls` that counts how many times a function
# was called. Store the counter as an attribute on the wrapper:
# wrapper.calls = 0 (then wrapper.calls += 1 on each call).
#   @count_calls
#   def tick(): pass
#   tick(); tick(); tick()
#   print(tick.calls)
# Expected output:
#   3
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 5 🟡 Medium - Timer that returns the time too
# Write `timer` that prints "<name> took X.XXXXs" and returns the
# original result. Decorate a function `waste_time(n)` that returns
# sum(i * i for i in range(n)) and call it with n = 100_000.
# Expected output (time will differ):
#   waste_time took 0.0071s
#   333328333350000
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 6 🟡 Medium - Decorator with arguments: max_calls
# Write a decorator WITH an argument `max_calls(n)`: the function can be
# called at most n times; after that it raises RuntimeError
# ("<name> can only be called <n> times").
#   @max_calls(2)
#   def send_email(): return "sent"
#   print(send_email()); print(send_email())
#   third call -> catch the error and print it
# Expected output:
#   sent
#   sent
#   send_email can only be called 2 times
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 7 🟡 Medium - Retry decorator
# Write `retry(times)` that calls the function again if it raises ANY
# exception, up to `times` attempts. Print "Attempt k failed" each
# time. If all fail, re-raise the last exception.
# Test with this function (it fails twice, then works):
#   attempts = {"n": 0}
#   @retry(times=3)
#   def flaky():
#       attempts["n"] += 1
#       if attempts["n"] < 3:
#           raise ValueError("not yet")
#       return "success"
#   print(flaky())
# Expected output:
#   Attempt 1 failed
#   Attempt 2 failed
#   success
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 8 🟡 Medium - Stacking order
# Write two decorators: `add_exclamation` (adds "!" to the returned
# string) and `make_title` (calls .title() on the returned string).
# Apply them in BOTH orders to a function returning "good morning"
# and print both results. Can you explain the difference?
# Expected output:
#   Good Morning!
#   Good Morning!
# Hint: here both orders give the same result. Now try with a function
# returning "hi" and decorators `add_exclamation` and `repeat_twice`
# (returns s + s). Print both orders - first with @repeat_twice on top,
# then with @add_exclamation on top:
#   hi!hi!
#   hihi!
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 9 🟡 Medium - Class-based context manager
# Write a class `Indenter` used with `with`. Each time you enter, the
# indent level goes up by 1; each time you exit, it goes down.
# It has a method print(text) that prints text with "    " * level.
#   with Indenter() as ind:
#       ind.print("level 1")
#       with ind:
#           ind.print("level 2")
#       ind.print("level 1 again")
# Expected output:
#     level 1
#         level 2
#     level 1 again
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 10 🟡 Medium - @contextmanager
# Write a generator-based context manager `section(title)` that prints
# "--- <title> ---" on enter and "--- end of <title> ---" on exit,
# EVEN IF an error happens inside (use try/finally).
#   with section("Report"):
#       print("data")
#   try:
#       with section("Broken"):
#           raise ValueError("oops")
#   except ValueError:
#       print("caught")
# Expected output:
#   --- Report ---
#   data
#   --- end of Report ---
#   --- Broken ---
#   --- end of Broken ---
#   caught
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 11 🔴 Hard - Cache with expiry
# Write a decorator with an argument `cache_for(seconds)` that caches
# results by arguments (args only), but a cached value expires after
# `seconds`. Store (value, time_saved) in a dict.
# Test:
#   @cache_for(0.2)
#   def slow_square(x):
#       print(f"computing {x}")
#       return x * x
#   print(slow_square(4)); print(slow_square(4))
#   time.sleep(0.3)
#   print(slow_square(4))
# Expected output:
#   computing 4
#   16
#   16
#   computing 4
#   16
# ------------------------------------------------------------------
# Your code here


# ------------------------------------------------------------------
# Exercise 12 🔴 Hard - Mini challenge: Transaction context manager
# You have a "bank" dict: accounts = {"ana": 100, "bo": 50}
# Write a context manager `transaction(accounts)` (class OR generator)
# that makes a COPY of the dict on enter, and if an exception happens
# inside the block, restores the dict to the copy (rollback), prints
# "Rolled back: <error>", and suppresses the error.
# If no error: prints "Committed".
# Then write a function transfer(accounts, src, dst, amount) that
# subtracts from src first, then raises ValueError("Insufficient funds")
# if src went below 0, otherwise adds to dst.
#   with transaction(accounts):
#       transfer(accounts, "ana", "bo", 30)
#   print(accounts)
#   with transaction(accounts):
#       transfer(accounts, "bo", "ana", 500)
#   print(accounts)
# Expected output:
#   Committed
#   {'ana': 70, 'bo': 80}
#   Rolled back: Insufficient funds
#   {'ana': 70, 'bo': 80}
# Hint: to restore the SAME dict object use accounts.clear() and
# accounts.update(backup).
# ------------------------------------------------------------------
# Your code here


print("exercises.py ran without errors.")

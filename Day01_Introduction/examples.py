"""
Day 1 - Introduction to Python
Examples for every concept in notes.md.

Run it:   python examples.py
Tip: type this file out yourself instead of copy-pasting!
"""

# ============================================================
print("\n=== 1. Your first program ===")
# ============================================================
print("Hello, World!")
print("Welcome to 30 Days of Python")


# ============================================================
print("\n=== 2. Checking the Python version from code ===")
# ============================================================
# In the terminal you type:  python --version
# Inside a program you can ask the 'sys' module (a built-in tool box).
import sys

print("Python version:", sys.version.split()[0])
print("Python program used:", sys.executable)


# ============================================================
print("\n=== 3. REPL vs script ===")
# ============================================================
# In the REPL, typing   2 + 3   shows 5 automatically.
# In a SCRIPT, the next line calculates 5 but shows NOTHING:
2 + 3
# To see the result in a script, you must print it:
print(2 + 3)


# ============================================================
print("\n=== 4. Python runs top to bottom ===")
# ============================================================
print("Step 1: wake up")
print("Step 2: drink coffee")
print("Step 3: learn Python")
# If line "Step 2" had a runtime error, Step 3 would never run.
# Example (commented out so this file keeps running):
# print(10 / 0)   # ZeroDivisionError: division by zero


# ============================================================
print("\n=== 5. print() basics ===")
# ============================================================
print("Text in double quotes")
print('Text in single quotes')
print("It's easy")           # ' inside "..."
print('She said "hi"')       # " inside '...'
print(42)                    # a whole number
print(3.5 + 1.5)             # a calculation -> 5.0
print()                      # an empty line
print("After the empty line")


# ============================================================
print("\n=== 6. print() with several values ===")
# ============================================================
print("Apples:", 5, "Price:", 1.2)
print("I am", 25, "years old")


# ============================================================
print("\n=== 7. The sep argument ===")
# ============================================================
print("2026", "12", "01", sep="-")       # 2026-12-01
print("a", "b", "c", sep="")             # abc
print("home", "user", "docs", sep="/")   # home/user/docs
print("Milk", "Bread", "Eggs", sep=" | ")
print("one", "two", "three", sep="\n")   # each on its own line


# ============================================================
print("\n=== 8. The end argument ===")
# ============================================================
print("Loading", end="")
print("...", end="")
print(" done!")

print("Tea", end=" & ")
print("Biscuits")

# sep and end together
print("A", "B", "C", sep=", ", end=".\n")


# ============================================================
print("\n=== 9. Escape characters ===")
# ============================================================
print("Line one\nLine two")
print("Name\tAge\tCity")
print("Ana\t25\tLisbon")
print("Raj\t31\tDelhi")
print("A backslash: \\")
print("A quote: \"Python\"")


# ============================================================
print("\n=== 10. Math inside print ===")
# ============================================================
print(10 + 5)        # 15
print(10 - 5)        # 5
print(10 * 5)        # 50
print(10 / 4)        # 2.5
print("10 + 5")      # in quotes = only text
print("=" * 20)      # repeat text 20 times


# ============================================================
print("\n=== 11. Real example: a shop receipt ===")
# ============================================================
print("=" * 25)
print("     CORNER SHOP")
print("=" * 25)
print("Milk", "1.20", sep="\t\t")
print("Bread", "2.50", sep="\t\t")
print("Eggs", "3.10", sep="\t\t")
print("-" * 25)
print("TOTAL", 1.20 + 2.50 + 3.10, sep="\t\t")
# Surprise! You may see 6.800000000000001 instead of 6.8.
# Computers store decimals in a tiny-error way. Day 3 explains this
# and Day 4 shows how to print exactly 2 decimals.
print("=" * 25)
print("Thank you!")


# ============================================================
print("\n=== 12. Comments ===")
# ============================================================
# This is a full-line comment. Python ignores it.
print("Comments are ignored")   # this is an inline comment
# print("This line is turned off, so it does not run")

# Several lines of notes:
# Comments explain WHY.
# The code itself already shows WHAT.
tax_rate = 0.2   # 20% VAT (good comment: explains the number)
print("Tax rate:", tax_rate)


# ============================================================
print("\n=== 13. Indentation (a preview) ===")
# ============================================================
# A line that ends with ':' starts a block.
# The lines inside the block are indented by 4 spaces.
age = 20
if age >= 18:
    print("You are an adult")    # inside the block
    print("You can vote")        # inside the block
print("Done")                    # outside the block


# ============================================================
print("\n=== 14. Errors (shown as comments so the file still runs) ===")
# ============================================================
# Each of these lines would stop the program. Try them one at a time
# in a separate file or in the REPL to see the real messages.
#
# print("Hello"          -> SyntaxError: '(' was never closed
# print("Hello)          -> SyntaxError: unterminated string literal
# Print("Hello")         -> NameError: name 'Print' is not defined
# print(Hello)           -> NameError: name 'Hello' is not defined
#     print("hi")        -> IndentationError: unexpected indent
# print(10 / 0)          -> ZeroDivisionError: division by zero
# print("Age: " + 25)    -> TypeError: can only concatenate str (not "int") to str
#
# How to read a traceback: start at the LAST line (error type + message),
# then look at the line number above it.
print("Read errors from the bottom up!")


# ============================================================
print("\n=== 15. The Zen of Python ===")
# ============================================================
# 'import this' prints the 19 rules of the Zen of Python.
import this

print("\nMy favourite line: Readability counts.")
print("\nEnd of Day 1 examples. Well done!")

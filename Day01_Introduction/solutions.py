"""
Day 1 - Solutions
Compare these with your own answers. There is often more than one
correct solution!
"""

# ------------------------------------------------------------
print("\n--- Exercise 1 ---")
# Two print() calls = two lines (print adds a new line at the end).
print("Hello, my name is Sam")
print("I live in Manchester")

# ------------------------------------------------------------
print("\n--- Exercise 2 ---")
# \n inside the text starts a new line.
print("Hello, my name is Sam\nI live in Manchester")

# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
# No quotes, so Python calculates. Note: / always gives a decimal (9.0).
print(125 + 75)
print(9 * 12)
print(100 - 37)
print(81 / 9)

# ------------------------------------------------------------
print("\n--- Exercise 4 ---")
# sep="/" replaces the default space between the values.
print(1, 12, 2026, sep="/")

# ------------------------------------------------------------
print("\n--- Exercise 5 ---")
# end=" " stops print() from going to a new line.
print("Ready...", end=" ")
print("Set...", end=" ")
print("Go!")

# ------------------------------------------------------------
print("\n--- Exercise 6 ---")
print("Good morning")        # closing quote was missing
print("Welcome")             # print must be lowercase
print("Score:", 100)         # can't use + between text and number; use a comma
print("Indented line")       # removed the spaces at the start

# ------------------------------------------------------------
print("\n--- Exercise 7 ---")
# A single \ starts an escape character, so we write \\ for one backslash.
print("C:\\Users\\Sam\\Documents")

# ------------------------------------------------------------
print("\n--- Exercise 8 ---")
# \t jumps to the next tab column, so the scores line up.
print("Name\tScore")
print("Ana\t88")
print("Ben\t92")
print("Chen\t75")

# ------------------------------------------------------------
print("\n--- Exercise 9 ---")
# The first "- " is part of the first item. The separator adds
# a new line PLUS "- " before every other item.
print("- Rice", "Tomatoes", "Olive oil", "Cheese", sep="\n- ")

# ------------------------------------------------------------
print("\n--- Exercise 10 ---")
# This program calculates how many minutes there are in one week.
# A week has 7 days, a day has 24 hours, an hour has 60 minutes.
print("Minutes in a week:", 7 * 24 * 60)   # days * hours * minutes

# ------------------------------------------------------------
print("\n--- Exercise 11 ---")
# Lines are made with string repetition. Python calculates the total.
print("=" * 30)
print("      PIZZA PALACE")
print("=" * 30)
print("Margherita", 12.50, sep="\t")   # 12.50 prints as 12.5
print("Cola", 4.00, sep="\t\t")        # short names need 2 tabs
print("Ice cream", 3.25, sep="\t")
print("-" * 30)
print("TOTAL", 12.50 + 4.00 + 3.25, sep="\t\t")
print("=" * 30)

# ------------------------------------------------------------
print("\n--- Exercise 12 ---")
# Every inside line is: "*" + 18 characters + "*"  = 20 characters.
print("*" * 20)
print("*", " " * 18, "*", sep="")
print("*     SAM LEE      *")
print("*  Python learner  *")
print("*", " " * 18, "*", sep="")
print("*" * 20)

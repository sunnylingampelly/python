"""
Day 13 - Comprehensions and Generator Basics
Run: python examples.py
Every section prints its results. No user input needed.
"""

import sys

print("\n=== 1. List comprehension basics ===")
# The long way: empty list + loop + append
squares_loop = []
for n in range(1, 6):
    squares_loop.append(n * n)
print("Loop:         ", squares_loop)

# The short way: list comprehension
squares = [n * n for n in range(1, 6)]
print("Comprehension:", squares)

names = ["ana", "bob", "chen"]
print("Upper:  ", [name.upper() for name in names])
print("Lengths:", [len(name) for name in names])
prices = ["10.5", "3", "7.25"]
print("Floats: ", [float(p) for p in prices])

print("\n=== 2. Filtering with if (at the end) ===")
nums = [5, 12, 7, 20, 3, 18]
print("nums:        ", nums)
print("n > 10:      ", [n for n in nums if n > 10])
print("even and >10:", [n for n in nums if n > 10 and n % 2 == 0])

words = ["apple", "", "kiwi", "", "mango"]
print("Non-empty words:", [w for w in words if w])  # "" is falsy

print("\n=== 3. if/else expression (at the front) ===")
age = 20
status = "adult" if age >= 18 else "child"
print("Conditional expression:", status)

labels = ["big" if n > 10 else "small" for n in nums]
print("Labels:", labels)

# Filter AND change at the same time
scores = [45, 90, None, 72, None, 30]
result = ["pass" if s >= 50 else "fail" for s in scores if s is not None]
print("Scores:", scores)
print("Result:", result)

# Replace negative numbers with 0 (same length as input)
temps = [3, -2, 5, -7, 0]
print("No negatives:", [t if t > 0 else 0 for t in temps])

print("\n=== 4. Dict comprehensions ===")
name_lengths = {name: len(name) for name in names}
print("Name lengths:", name_lengths)

shop_prices = {"apple": 1.20, "bread": 2.50, "milk": 0.99}
sale = {item: round(p * 0.9, 2) for item, p in shop_prices.items()}
print("10% off:     ", sale)

grades = {"Ana": 85, "Bob": 42, "Chen": 67}
passed = {name: g for name, g in grades.items() if g >= 50}
print("Passed:      ", passed)

codes = {"US": "United States", "IN": "India"}
print("Swapped:     ", {country: code for code, country in codes.items()})

keys = ["name", "age", "city"]
values = ["Ravi", 28, "Pune"]
print("From zip:    ", {k: v for k, v in zip(keys, values)})

# Count letters in a word
word = "banana"
print("Letter count:", {ch: word.count(ch) for ch in word})

print("\n=== 5. Set comprehensions ===")
emails = ["a@x.com", "b@y.com", "c@x.com", "d@z.com"]
domains = {e.split("@")[1] for e in emails}
print("Domains (sorted):", sorted(domains))  # sorted() so output is stable

mixed = ["Hello", "hello", "HELLO", "world"]
print("Unique lower:    ", sorted({w.lower() for w in mixed}))

print("Empty {} is a", type({}).__name__, "| set() is a", type(set()).__name__)
print("tuple(...) from generator:", tuple(x * 10 for x in range(3)))

print("\n=== 6. Nested comprehensions ===")
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Flatten: outer loop first, inner loop second (same as normal loops)
flat = [x for row in matrix for x in row]
print("Flatten:", flat)

pairs = [(a, b) for a in [1, 2] for b in ["x", "y"]]
print("Pairs:  ", pairs)

table = [[row * col for col in range(1, 4)] for row in range(1, 4)]
print("Times table:")
for row in table:
    print("   ", row)

small = [[1, 2, 3],
         [4, 5, 6]]
transposed = [[row[i] for row in small] for i in range(len(small[0]))]
print("Transpose:       ", transposed)
print("Transpose (zip): ", [list(col) for col in zip(*small)])

# Flatten + filter: all even numbers in the matrix
print("Even in matrix:  ", [x for row in matrix for x in row if x % 2 == 0])

print("\n=== 7. Readability: when a loop is better ===")
# Too clever (works, but hard to read):
clever = [x * y for x in range(6) if x % 2 for y in range(x) if y > 1]
print("Clever one-liner:", clever)

# Same logic as a normal loop - easier to read and to debug:
clear = []
for x in range(6):
    if x % 2:                 # x is odd
        for y in range(x):
            if y > 1:
                clear.append(x * y)
print("Clear loop:      ", clear)

# Side effects belong in a loop, NOT a comprehension
bad = [print("  printing", n) for n in range(2)]
print("Useless list from print-comprehension:", bad)

print("\n=== 8. Generator expressions ===")
squares_list = [n * n for n in range(5)]
squares_gen = (n * n for n in range(5))
print("List:", squares_list)
print("Gen type:", type(squares_gen).__name__)

gen = (n * n for n in range(5))
print("next(gen):", next(gen))
print("next(gen):", next(gen))
print("list(gen) - the rest:", list(gen))
print("list(gen) again (used up):", list(gen))

print("Sum of squares 1..100:", sum(n * n for n in range(1, 101)))
langs = ["python", "is", "fun"]
print("any len > 5:", any(len(w) > 5 for w in langs))
print("all len > 1:", all(len(w) > 1 for w in langs))
print("max length: ", max(len(w) for w in langs))
print("joined:     ", ", ".join(w.upper() for w in langs))

print("\n=== 9. Generator functions with yield ===")


def count_up_to(limit):
    """Yield 1, 2, ..., limit, one at a time."""
    n = 1
    while n <= limit:
        print(f"    (generator: about to yield {n})")
        yield n           # give n back and pause here
        n += 1            # continue from here next time


counter = count_up_to(3)
print("Created generator - no code has run yet")
print("next ->", next(counter))
print("next ->", next(counter))
print("next ->", next(counter))
try:
    next(counter)
except StopIteration:
    print("StopIteration: the generator is finished")


def even_numbers(limit):
    for n in range(0, limit + 1, 2):
        yield n


print("Evens up to 10:", list(even_numbers(10)))


def fibonacci():
    """Infinite generator - fine, because values are made only on request."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


fib = fibonacci()
print("First 10 Fibonacci:", [next(fib) for _ in range(10)])


def chunks(items, size):
    """Yield items in groups of `size`."""
    for i in range(0, len(items), size):
        yield items[i:i + size]


for batch in chunks(list(range(1, 8)), 3):
    print("Batch:", batch)

print("\n=== 10. Lazy evaluation and memory ===")
N = 1_000_000
big_list = [n for n in range(N)]
big_gen = (n for n in range(N))
print(f"List of {N:,} ints: {sys.getsizeof(big_list):,} bytes")
print(f"Generator for same: {sys.getsizeof(big_gen):,} bytes")

# Both give the same total; the generator never stores all values
print("sum(list):", sum(big_list))
print("sum(gen): ", sum(big_gen))

# Lazy: work happens only when needed
def noisy_square(n):
    print(f"    computing {n}*{n}")
    return n * n


lazy = (noisy_square(n) for n in range(1, 4))
print("Generator created - nothing computed yet")
print("First value:", next(lazy))
print("Done (2 and 3 were never computed)")

print("\nAll examples finished.")

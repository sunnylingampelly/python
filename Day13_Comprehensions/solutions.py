"""
Day 13 - Solutions: Comprehensions and Generators
Compare these with your own answers. Different code can also be correct!
"""

import sys

# Exercise 1 - simple list comprehension
print("\n--- Exercise 1 ---")
print([n ** 3 for n in range(1, 7)])

# Exercise 2 - filter (if at the end) + transform
print("\n--- Exercise 2 ---")
words = ["sun", "planet", "moon", "galaxy", "star", "comet"]
print([w.upper() for w in words if len(w) > 4])

# Exercise 3 - if/else expression at the front (same length)
print("\n--- Exercise 3 ---")
numbers = [3, 8, 11, 14, 0]
print(["even" if n % 2 == 0 else "odd" for n in numbers])

# Exercise 4 - dict comprehension
print("\n--- Exercise 4 ---")
fruits = ["apple", "fig", "banana"]
print({f: len(f) for f in fruits})

# Exercise 5 - set comprehension removes duplicates
print("\n--- Exercise 5 ---")
names = ["Alice", "bob", "Anna", "Ben", "carl", "Chris"]
first_letters = {name[0].lower() for name in names}
print(sorted(first_letters))

# Exercise 6 - dict comprehension with filter and new values
print("\n--- Exercise 6 ---")
stock = {"keyboard": 45.0, "monitor": 199.99, "mouse": 19.5, "chair": 120.0}
euros = {item: round(price * 0.92, 2) for item, price in stock.items() if price > 50}
print(euros)

# Exercise 7 - flatten (outer loop first) + filter
print("\n--- Exercise 7 ---")
nested = [[1, -2, 3], [-4, 5], [6, -7, 8, 9]]
print([x for sub in nested for x in sub if x > 0])

# Exercise 8 - transpose with a nested comprehension
print("\n--- Exercise 8 ---")
grid = [[1, 2],
        [3, 4],
        [5, 6]]
# For each column index i, collect row[i] from every row
print([[row[i] for row in grid] for i in range(len(grid[0]))])

# Exercise 9 - generator expressions inside sum() and any()
print("\n--- Exercise 9 ---")
print(sum(n for n in range(1, 1001) if n % 7 == 0))
tags = ["python", "#coding", "learn"]
print(any(t.startswith("#") for t in tags))

# Exercise 10 - generator function with a final extra yield
print("\n--- Exercise 10 ---")


def countdown(n):
    while n > 0:
        yield n
        n -= 1
    yield "Liftoff!"


for value in countdown(5):
    print(value, end=" ")
print()  # new line after the loop

# Exercise 11 - infinite generator + break
print("\n--- Exercise 11 ---")


def squares_forever():
    n = 1
    while True:
        yield n * n
        n += 1


even_squares = []
for sq in squares_forever():
    if sq % 2 == 0:
        even_squares.append(sq)
    if len(even_squares) == 8:
        break        # we MUST stop ourselves - the generator never ends
print(even_squares)

# Exercise 12 - word report
print("\n--- Exercise 12 ---")
sentence = "The cat sat. The dog sat, the bird sang. A cat ran."

# a) clean words
clean = [w.lower().replace(".", "").replace(",", "") for w in sentence.split()]
print(clean)

# b) counts only for words that appear 2+ times
#    Looping over `clean` keeps first-appearance order; a dict key that
#    appears again is simply overwritten with the same count.
counts = {w: clean.count(w) for w in clean if clean.count(w) >= 2}
print(counts)

# c) memory comparison (on small data a generator can even be BIGGER
#    than a tiny list, which is why we repeat the words 1000 times)
big_words = clean * 1000
lengths_list = [len(w) for w in big_words]
lengths_gen = (len(w) for w in big_words)
print("Generator smaller:", sys.getsizeof(lengths_gen) < sys.getsizeof(lengths_list))

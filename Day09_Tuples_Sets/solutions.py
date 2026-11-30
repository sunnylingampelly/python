"""
Day 9 - Tuples and Sets: solutions
Compare with your own answers. Different code can also be correct!
"""

from collections import namedtuple

# ---------------------------------------------------------------
print("\n--- Exercise 1 ---")
product = ("Laptop", 899.99, 5)
name, price, stock = product
print(f"{name} costs ${price} ({stock} in stock)")

# ---------------------------------------------------------------
print("\n--- Exercise 2 ---")
single = ("admin",)          # the comma makes it a tuple
print(single)
print(type(single))

# ---------------------------------------------------------------
print("\n--- Exercise 3 ---")
visits = ["ana", "ben", "ana", "cy", "ben", "ana", "dee"]
unique = set(visits)
print("Unique visitors:", len(unique))
print(sorted(unique))

# ---------------------------------------------------------------
print("\n--- Exercise 4 ---")
banned = {"spam", "virus", "fake"}
banned.discard("spam")
banned.discard("scam")       # not in the set -> discard() does not complain
print(sorted(banned))

# ---------------------------------------------------------------
print("\n--- Exercise 5 ---")
a = 1
b = 2
x = 10
y = 20
z = 30
a, b = b, a
x, y, z = y, z, x
print(f"a = {a}, b = {b}")
print(f"x = {x}, y = {y}, z = {z}")

# ---------------------------------------------------------------
print("\n--- Exercise 6 ---")
ana_friends = {"bob", "carl", "dina"}
ben_friends = {"carl", "dina", "eli", "fay"}
print("Common:", sorted(ana_friends & ben_friends))
print("Only Ana:", sorted(ana_friends - ben_friends))
print("All:", sorted(ana_friends | ben_friends))

# ---------------------------------------------------------------
print("\n--- Exercise 7 ---")
required = {"python", "sql", "docker"}
candidate = {"python", "sql", "excel", "git"}
print("Has all required skills:", required <= candidate)
print("Missing:", sorted(required - candidate))
print("Extra:", sorted(candidate - required))

# ---------------------------------------------------------------
print("\n--- Exercise 8 ---")
records = [("Ana", 91), ("Ben", 72), ("Cy", 85), ("Dee", 64)]
top_name = ""
top_score = -1
for name, score in records:          # unpacking in the for line
    if score >= 80:
        print(f"{name} - {score}")
    if score > top_score:
        top_name, top_score = name, score
print("Top student:", top_name)

# ---------------------------------------------------------------
print("\n--- Exercise 9 ---")
Book = namedtuple("Book", ["title", "author", "year"])
books = [
    Book("1984", "George Orwell", 1949),
    Book("Brave New World", "Aldous Huxley", 1932),
    Book("Fahrenheit 451", "Ray Bradbury", 1953),
]
for book in books:
    if book.year < 1950:
        print(f"{book.title} by {book.author} ({book.year})")

# ---------------------------------------------------------------
print("\n--- Exercise 10 ---")
old_packages = ["requests", "flask", "pytest"]
new_packages = ["requests", "pytest", "numpy", "pandas"]
old_set = set(old_packages)
new_set = set(new_packages)
print("Added:", sorted(new_set - old_set))
print("Removed:", sorted(old_set - new_set))
print("Changed:", sorted(old_set ^ new_set))

# ---------------------------------------------------------------
print("\n--- Exercise 11 ---")
moves = "URRDLLUR"
x, y = 0, 0
visited = {(0, 0)}
returned = False
for move in moves:
    match move:
        case "U":
            y += 1
        case "D":
            y -= 1
        case "R":
            x += 1
        case "L":
            x -= 1
    position = (x, y)                # tuples are hashable -> OK in a set
    visited.add(position)
    if position == (0, 0):
        returned = True
print("Unique cells:", len(visited))
print("Final position:", (x, y))
print("Returned to start:", returned)

# ---------------------------------------------------------------
print("\n--- Exercise 12 ---")
nums = [3, 7, 1, 9, 4, 6, 7, 3, 5]
target = 10
seen = set()
pairs = set()
for n in nums:
    needed = target - n
    if needed in seen:               # O(1) lookup thanks to the set
        pairs.add((min(n, needed), max(n, needed)))
    seen.add(n)
print("Pairs:", sorted(pairs))

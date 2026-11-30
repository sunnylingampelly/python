"""
Day 8 - Lists: solutions
Compare with your own answers. Different code can also be correct!
"""

import copy

# ---------------------------------------------------------------
print("\n--- Exercise 1 ---")
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
print("First:", days[0])
print("Last:", days[-1])
print("Middle:", days[len(days) // 2])     # 7 // 2 = 3 -> "Thu"

# ---------------------------------------------------------------
print("\n--- Exercise 2 ---")
cart = ["milk", "bread"]
cart.append("eggs")
cart.insert(0, "butter")
cart.extend(["tea", "rice"])      # one call, many items
cart.remove("bread")
print(cart)
print("Items:", len(cart))

# ---------------------------------------------------------------
print("\n--- Exercise 3 ---")
scores = [72, 88, 55, 98, 61, 85]
total = sum(scores)
average = total / len(scores)
print(f"Min: {min(scores)} | Max: {max(scores)} | Total: {total} | Average: {average:.2f}")

# ---------------------------------------------------------------
print("\n--- Exercise 4 ---")
nums = list(range(1, 11))
print(nums[:3])
print(nums[-3:])
print(nums[::2])
print(nums[::-1])

# ---------------------------------------------------------------
print("\n--- Exercise 5 ---")
numbers = [12, 7, 4, 15, 8, 3, 20]
evens = []
odds = []
for n in numbers:
    if n % 2 == 0:
        evens.append(n)
    else:
        odds.append(n)
print("Evens:", evens)
print("Odds:", odds)

# ---------------------------------------------------------------
print("\n--- Exercise 6 ---")
colors = ["red", "blue", "red", "green", "blue", "yellow", "red"]
unique = []
for c in colors:
    if c not in unique:       # only add the first time we see it
        unique.append(c)
print(unique)

# ---------------------------------------------------------------
print("\n--- Exercise 7 ---")
prices = [12.5, 99.9, 30.5, 8.0, 45.0]
top3 = sorted(prices, reverse=True)[:3]   # sorted() makes a NEW list
print("Top 3:", top3)
print("Original:", prices)

# ---------------------------------------------------------------
print("\n--- Exercise 8 ---")
team = [["Ana", "Ben"], ["Cy", "Dee"]]
backup = copy.deepcopy(team)   # nested list -> need a DEEP copy
backup[0].append("Eve")
print("team:  ", team)
print("backup:", backup)

# ---------------------------------------------------------------
print("\n--- Exercise 9 ---")
record = "Lena;lena@mail.com;python;sql;excel"
name, email, *tags = record.split(";")
print("Name:", name)
print("Email:", email)
print("Tags:", tags)

# ---------------------------------------------------------------
print("\n--- Exercise 10 ---")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
row_sums = []
for row in matrix:
    row_sums.append(sum(row))

col_sums = []
for c in range(len(matrix[0])):
    total = 0
    for row in matrix:
        total += row[c]
    col_sums.append(total)

diagonal = []
for i in range(len(matrix)):
    diagonal.append(matrix[i][i])    # row index == column index

print("Row sums:", row_sums)
print("Column sums:", col_sums)
print("Diagonal:", diagonal)

# ---------------------------------------------------------------
print("\n--- Exercise 11 ---")
values = [17, 42, 8, 99, 42, 99, 3]
largest = None
second = None
for v in values:
    if largest is None or v > largest:
        second = largest      # the old largest becomes second
        largest = v
    elif v != largest and (second is None or v > second):
        second = v
print("Second largest:", second)

# ---------------------------------------------------------------
print("\n--- Exercise 12 ---")
data = [1, 2, 3, 4, 5, 6, 7]
k = 3
k_safe = k % len(data)                 # rotating by 7 = no change
rotated = data[-k_safe:] + data[:-k_safe]
print("Rotated:", rotated)

k_big = 10 % len(data)                 # 10 % 7 = 3
print("Rotated by 10:", data[-k_big:] + data[:-k_big])
# Note: if k_safe is 0, data[-0:] is the whole list and data[:-0] is empty,
# so the result is still correct (the same list).

size = 3
chunks = []
for start in range(0, len(data), size):
    chunks.append(data[start:start + size])   # slices never go out of range
print("Chunks:", chunks)

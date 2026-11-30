"""
Day 8 - Lists: runnable examples
Run:  python examples.py
Read the output next to the code. Change values and run again!
"""

import copy

print("\n=== 1. Creating lists ===")
empty = []
fruits = ["apple", "banana", "cherry"]
mixed = [1, "two", 3.0, True, None]
numbers = list(range(1, 6))
letters = list("hello")
words = "red green blue".split()
zeros = [0] * 5
print("empty:  ", empty)
print("fruits: ", fruits)
print("mixed:  ", mixed)
print("numbers:", numbers)
print("letters:", letters)
print("words:  ", words)
print("zeros:  ", zeros)
print("len(fruits) =", len(fruits))

print("\n=== 2. Indexing ===")
fruits = ["apple", "banana", "cherry", "mango"]
print("fruits[0]  =", fruits[0])
print("fruits[2]  =", fruits[2])
print("fruits[-1] =", fruits[-1])
print("fruits[-2] =", fruits[-2])
print("last valid index =", len(fruits) - 1)
# fruits[10] would raise IndexError: list index out of range

print("\n=== 3. Slicing ===")
nums = [10, 20, 30, 40, 50, 60]
print("nums[1:4]   =", nums[1:4])
print("nums[:3]    =", nums[:3])
print("nums[3:]    =", nums[3:])
print("nums[-2:]   =", nums[-2:])
print("nums[::2]   =", nums[::2])
print("nums[::-1]  =", nums[::-1])
print("nums[4:100] =", nums[4:100], "(no error, just fewer items)")
print("nums[10:20] =", nums[10:20])

print("\n=== 4. Mutability ===")
pets = ["cat", "dog", "fish"]
pets[0] = "bird"
print("after pets[0] = 'bird':", pets)
nums = [1, 2, 3, 4, 5]
nums[1:3] = [20, 30]
print("replace a slice:      ", nums)
nums[1:3] = []
print("delete a slice:       ", nums)
nums = [1, 2, 3, 4, 5]
del nums[0]
print("del nums[0]:          ", nums)
del nums[-2:]
print("del nums[-2:]:        ", nums)

print("\n=== 5a. Adding items: append / insert / extend ===")
cart = ["milk"]
cart.append("bread")
print("append('bread'):     ", cart)
cart.insert(0, "eggs")
print("insert(0, 'eggs'):   ", cart)
cart.extend(["rice", "tea"])
print("extend([...]):       ", cart)
a = [1, 2]
a.append([3, 4])
b = [1, 2]
b.extend([3, 4])
print("append a list ->", a)
print("extend a list ->", b)
print("[1, 2] + [3, 4] =", [1, 2] + [3, 4])

print("\n=== 5b. Removing items: remove / pop / clear ===")
cart = ["eggs", "milk", "bread", "milk"]
cart.remove("milk")
print("remove('milk'):", cart, "(only the first one)")
last = cart.pop()
print("pop() returned", repr(last), "->", cart)
first = cart.pop(0)
print("pop(0) returned", repr(first), "->", cart)
cart.clear()
print("clear():", cart)
if "pizza" in cart:          # safe remove: check first
    cart.remove("pizza")
print("safe remove of a missing item: no error")

print("\n=== 5c. Finding and counting: index / count / in ===")
letters = ["a", "b", "c", "b", "b"]
print("index('b') =", letters.index("b"))
print("count('b') =", letters.count("b"))
print("'z' in letters =", "z" in letters)

print("\n=== 5d. Sorting and reversing ===")
nums = [5, 2, 9, 1]
nums.sort()
print("sort():             ", nums)
nums.sort(reverse=True)
print("sort(reverse=True): ", nums)
nums.reverse()
print("reverse():          ", nums)
names = ["bob", "alice", "Carol"]
names.sort()
print("names sorted:        ", names, "(capital letters first)")
names.sort(key=str.lower)
print("sorted ignoring case:", names)
words = ["kiwi", "banana", "fig"]
words.sort(key=len)
print("sorted by length:    ", words)

print("\n=== 6. sorted() vs .sort() ===")
original = [3, 1, 2]
new = sorted(original)
print("original:", original, " new:", new)
print("sorted('python') =", sorted("python"))
result = original.sort()
print("result of .sort() is", result, "-> original is now", original)
print("list(reversed([1, 2, 3])) =", list(reversed([1, 2, 3])))

print("\n=== 7a. Aliasing ===")
a = [1, 2, 3]
b = a                 # same list, two names
b.append(4)
print("a =", a, " b =", b, " a is b:", a is b)

print("\n=== 7b. Real copies ===")
a = [1, 2, 3]
b = a.copy()          # also a[:] or list(a)
b.append(4)
print("a =", a, " b =", b)
print("a == [1, 2, 3]:", a == [1, 2, 3], "| a is b:", a is b)

print("\n=== 7c. Shallow copy trap ===")
grid = [[1, 2], [3, 4]]
shallow = grid.copy()
shallow[0].append(99)
print("after changing the shallow copy, grid =", grid)
grid = [[1, 2], [3, 4]]
deep = copy.deepcopy(grid)
deep[0].append(99)
print("after changing the deep copy,    grid =", grid, " deep =", deep)

print("\n=== 7d. The [[0] * 3] * 3 trap ===")
board = [[0] * 3] * 3
board[0][0] = 1
print("wrong board:", board)
board = []
for _ in range(3):
    board.append([0] * 3)
board[0][0] = 1
print("right board:", board)

print("\n=== 8. Nested lists / matrices ===")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print("matrix[0] =", matrix[0])
print("matrix[1][2] =", matrix[1][2])
print("rows:", len(matrix), " cols:", len(matrix[0]))
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()
print("row sums:", end=" ")
for row in matrix:
    print(sum(row), end=" ")
print()
col_1 = []
for row in matrix:
    col_1.append(row[1])
print("column 1:", col_1)
# Transpose (rows become columns) with nested loops
transposed = []
for c in range(len(matrix[0])):
    new_row = []
    for r in range(len(matrix)):
        new_row.append(matrix[r][c])
    transposed.append(new_row)
print("transposed:", transposed)
# Cinema seats
seats = [["O", "O", "X"], ["X", "O", "O"]]
seats[0][1] = "X"
print("cinema seats:")
for row in seats:
    print("  " + " ".join(row))

print("\n=== 9. Looping patterns ===")
for fruit in ["apple", "banana"]:
    print("item:", fruit.upper())
tasks = ["wash car", "buy milk"]
for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")
names = ["Ana", "Ben"]
ages = [31, 25]
for name, age in zip(names, ages):
    print(f"{name} is {age}")
prices = [10, 25, 40]
with_tax = []
for p in prices:
    with_tax.append(p * 1.2)
print("accumulator, prices with tax:", with_tax)
numbers = [5, 12, 7, 20, 3]
big = []
for n in numbers:
    if n > 6:
        big.append(n)
print("filter, numbers > 6:", big)
emails = ["a@x.com", "admin@site.com", "b@x.com"]
found = None
for e in emails:
    if e.startswith("admin"):
        found = e
        break
print("first admin email:", found)
# Removing while looping - the bug, and the fix
nums = [1, 2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
print("bug - removing while looping:", nums)
nums = [1, 2, 2, 3]
for n in nums[:]:           # loop over a COPY
    if n == 2:
        nums.remove(n)
print("fix - loop over a copy:      ", nums)

print("\n=== 10. Unpacking ===")
x, y = [3, 7]
print("x, y =", x, y)
first, *rest = [1, 2, 3, 4]
print("first:", first, " rest:", rest)
*start, last = [1, 2, 3, 4]
print("start:", start, " last:", last)
head, *middle, tail = ["start", "a", "b", "c", "end"]
print("middle:", middle)
line = "Maria,29,Lisbon,Developer"
name, age, *other = line.split(",")
print("CSV line ->", name, age, other)
nums = [1, 2, 3]
print("print(*nums) ->", *nums)
print("[0, *nums, 4] =", [0, *nums, 4])
colors = ["red", "blue"]
colors[0], colors[1] = colors[1], colors[0]
print("swapped:", colors)

print("\n=== 11. Built-ins: len / min / max / sum / in ===")
temps = [21.5, 19.0, 25.3, 23.1]
print("len:", len(temps), " min:", min(temps), " max:", max(temps))
print("sum:", round(sum(temps), 2), " average:", round(sum(temps) / len(temps), 2))
print("25.3 in temps:", 25.3 in temps, "| 30 not in temps:", 30 not in temps)
empty = []
if empty:
    print("max:", max(empty))
else:
    print("empty list -> skip max() to avoid ValueError")
print("max of strings:", max(["pear", "apple"]))
print("[1, 2] < [1, 3]:", [1, 2] < [1, 3])
print(" ".join(["Python", "is", "fun"]))
print("-".join(["2026", "12", "08"]))

print("\nDone! All Day 8 examples ran.")

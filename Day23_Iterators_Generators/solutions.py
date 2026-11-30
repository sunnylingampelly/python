"""
Day 23 - Solutions: Iterators, Generators, itertools, functools
Run:  python solutions.py
"""

import functools
import itertools
import operator


print("\n=== Exercise 1 ===")
it = iter("abc")
print(next(it), next(it), next(it))
print(next(it, "END"))


print("\n=== Exercise 2 ===")
def evens(limit):
    for n in range(0, limit + 1, 2):
        yield n


print(list(evens(10)))


print("\n=== Exercise 3 ===")
words = ["python", "is", "really", "fun"]
print(sum(len(w) for w in words))


print("\n=== Exercise 4 ===")
class Steps:
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.stop:
            raise StopIteration
        value = self.current
        self.current += self.step
        return value


print(list(Steps(0, 1, 0.25)))
print(list(Steps(10, 20, 5)))


print("\n=== Exercise 5 ===")
def squares():
    n = 1
    while True:  # infinite, but lazy
        yield n * n
        n += 1


print(list(itertools.islice(squares(), 6)))
print(list(itertools.takewhile(lambda x: x < 50, squares())))


print("\n=== Exercise 6 ===")
def only_numbers(lines):
    for line in lines:
        try:
            yield int(line)
        except ValueError:
            continue  # skip bad lines


def only_positive(nums):
    for n in nums:
        if n > 0:
            yield n


def doubled(nums):
    for n in nums:
        yield n * 2


lines = ["10", "abc", "25", "", "-4", "7", "x1", "100"]
print(list(doubled(only_positive(only_numbers(lines)))))


print("\n=== Exercise 7 ===")
def walk(tree):
    for name, children in tree.items():
        yield name
        yield from walk(children)  # recursion


tree = {"root": {"docs": {"a.txt": {}, "b.txt": {}}, "img": {"c.png": {}}}}
print(list(walk(tree)))


print("\n=== Exercise 8 ===")
words = ["banana", "apple", "cherry", "avocado", "blueberry", "apricot"]
words.sort()  # sorting alphabetically also sorts by first letter
grouped = {letter: list(group) for letter, group in itertools.groupby(words, key=lambda w: w[0])}
print(grouped)


print("\n=== Exercise 9 ===")
print(len(list(itertools.permutations("ABCD", 3))))
print(["&".join(team) for team in itertools.combinations(["Ana", "Bo", "Cy", "Di"], 2)])
print([pair for pair in itertools.product(range(1, 7), repeat=2) if sum(pair) == 10])


print("\n=== Exercise 10 ===")
print(functools.reduce(operator.mul, [2, 3, 4, 5]))


def convert(value, factor, offset):
    return value * factor + offset


celsius_to_f = functools.partial(convert, factor=1.8, offset=32)
print(celsius_to_f(100))
print(list(itertools.accumulate([5, 10, -3, 8])))


print("\n=== Exercise 11 ===")
@functools.lru_cache(maxsize=None)
def paths(rows, cols):
    if rows == 1 or cols == 1:
        return 1
    return paths(rows - 1, cols) + paths(rows, cols - 1)


print(paths(3, 3))
print(paths(18, 18))


print("\n=== Exercise 12 ===")
raw = [
    "date,region,amount",
    "2026-12-01,North,120.50",
    "2026-12-01,South,80.00",
    "2026-12-02,North,not_a_number",
    "2026-12-02,East,200.00",
    "2026-12-03,South,40.25",
    "2026-12-03,North,99.50",
]


def parse(lines):
    rows = iter(lines)
    next(rows, None)  # skip the header
    for line in rows:
        date, region, amount = line.split(",")
        try:
            yield {"date": date, "region": region, "amount": float(amount)}
        except ValueError:
            continue


by_region = sorted(parse(raw), key=lambda r: r["region"])
for region, group in itertools.groupby(by_region, key=lambda r: r["region"]):
    total = sum(r["amount"] for r in group)
    print(f"{region}: {total:.2f}")

amounts = (r["amount"] for r in parse(raw))  # a fresh generator, original order
print([round(x, 2) for x in itertools.accumulate(amounts)])

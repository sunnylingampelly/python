"""
Day 23 - Iterators, Generators in depth, itertools, functools
Run:  python examples.py
"""

import operator
import sys
import tempfile
from functools import reduce, partial, lru_cache, cache, total_ordering
from itertools import (count, cycle, repeat, islice, chain, zip_longest, groupby,
                       product, permutations, combinations, accumulate,
                       pairwise, batched, takewhile, dropwhile)
from pathlib import Path


# ------------------------------------------------------------------
print("\n=== 1. iter() and next() by hand ===")
# ------------------------------------------------------------------
colors = ["red", "green", "blue"]
it = iter(colors)
print(next(it), next(it), next(it))
try:
    next(it)
except StopIteration:
    print("StopIteration: no more items")
print("next with default:", next(it, "done"))

# What a for loop does behind the scenes
it = iter(colors)
while True:
    try:
        color = next(it)
    except StopIteration:
        break
    print("  manual loop:", color)

# Iterators get used up
doubled = map(lambda x: x * 2, [1, 2, 3])
print("first list():", list(doubled), "| second list():", list(doubled))
print("list is iterable but not an iterator:", hasattr(colors, "__next__"))


# ------------------------------------------------------------------
print("\n=== 2. An iterator class ===")
# ------------------------------------------------------------------
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


cd = Countdown(3)
print("first loop:", list(cd), "| second loop:", list(cd), "<- used up")


class ReusableCountdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):  # a generator -> new iterator every time
        n = self.start
        while n > 0:
            yield n
            n -= 1


rc = ReusableCountdown(3)
print("reusable:", list(rc), list(rc))


# ------------------------------------------------------------------
print("\n=== 3. Generators pause and resume ===")
# ------------------------------------------------------------------
def count_up_to(n):
    print("  (generator starting)")
    i = 1
    while i <= n:
        yield i
        i += 1
    print("  (generator finished)")


gen = count_up_to(3)
print("created generator:", type(gen).__name__)
print("next ->", next(gen))
print("next ->", next(gen))
print("next ->", next(gen))
print("next ->", next(gen, "end"))


# ------------------------------------------------------------------
print("\n=== 4. Memory: list vs generator ===")
# ------------------------------------------------------------------
big_list = [x * x for x in range(1_000_000)]
big_gen = (x * x for x in range(1_000_000))
print(f"list: {sys.getsizeof(big_list):,} bytes | generator: {sys.getsizeof(big_gen)} bytes")
print("sum of squares 0..9:", sum(x * x for x in range(10)))
del big_list


# ------------------------------------------------------------------
print("\n=== 5. Generator pipeline over a log file ===")
# ------------------------------------------------------------------
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")


def only_level(lines, level):
    for line in lines:
        if f"| {level} |" in line:
            yield line


def extract_message(lines):
    for line in lines:
        yield line.split(" - ", 1)[1]


with tempfile.TemporaryDirectory() as tmp:
    log_path = Path(tmp) / "app.log"
    # create a fake log file with 10 000 lines
    with open(log_path, "w", encoding="utf-8") as f:
        for i in range(10_000):
            level = "ERROR" if i % 1000 == 0 else "INFO"
            f.write(f"2026-12-23 10:{i % 60:02d} | {level} | worker - event number {i}\n")

    pipeline = extract_message(only_level(read_lines(log_path), "ERROR"))
    print("pipeline object:", type(pipeline).__name__, "(nothing read yet)")
    for msg in islice(pipeline, 3):
        print("  ", msg)
    # We stopped early, so read_lines() is still paused INSIDE its 'with'
    # block and the file is still open. close() finishes the generators
    # (and closes the file). On Windows an open file cannot be deleted!
    pipeline.close()

    # same idea with generator expressions
    with open(log_path, encoding="utf-8") as f:
        error_count = sum(1 for line in f if "| ERROR |" in line)
    print("total ERROR lines:", error_count)


# ------------------------------------------------------------------
print("\n=== 6. yield from and recursive generators ===")
# ------------------------------------------------------------------
def letters_and_numbers():
    yield from [1, 2]
    yield from "ab"


print(list(letters_and_numbers()))


def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


print(list(flatten([1, [2, [3, [4]], 5], 6])))


# ------------------------------------------------------------------
print("\n=== 7. Infinite generators and send() ===")
# ------------------------------------------------------------------
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


fib_gen = fibonacci()
print("first 10 fib:", [next(fib_gen) for _ in range(10)])
print("fib numbers below 100:", list(takewhile(lambda x: x < 100, fibonacci())))


def id_generator(prefix):
    for n in count(1):
        yield f"{prefix}{n:04d}"


ids = id_generator("USER-")
print("ids:", next(ids), next(ids), next(ids))


def running_average():
    total, n, average = 0, 0, None
    while True:
        value = yield average
        total += value
        n += 1
        average = total / n


avg = running_average()
next(avg)  # prime it
print("running average:", avg.send(10), avg.send(20), avg.send(30))


# ------------------------------------------------------------------
print("\n=== 8. itertools: infinite iterators + islice ===")
# ------------------------------------------------------------------
print("count(10, 5):", list(islice(count(10, 5), 4)))
print("cycle('AB'):", list(islice(cycle("AB"), 5)))
print("repeat('hi', 3):", list(repeat("hi", 3)))
print("islice(range(20), 2, 10, 3):", list(islice(range(20), 2, 10, 3)))
players = cycle(["Ana", "Bo", "Cy"])
print("turns:", [next(players) for _ in range(5)])


# ------------------------------------------------------------------
print("\n=== 9. itertools: chain, zip_longest, pairwise, batched ===")
# ------------------------------------------------------------------
print("chain:", list(chain([1, 2], (3, 4), "ab")))
print("chain.from_iterable:", list(chain.from_iterable([[1, 2], [3], [4, 5]])))
print("zip:", list(zip("abc", [1, 2])))
print("zip_longest:", list(zip_longest("abc", [1, 2], fillvalue=0)))
print("pairwise:", list(pairwise([1, 2, 3, 4])))
temps = [20, 22, 21, 25]
print("daily change:", [b - a for a, b in pairwise(temps)])
print("batched:", list(batched(range(7), 3)))


# ------------------------------------------------------------------
print("\n=== 10. itertools: groupby ===")
# ------------------------------------------------------------------
people = [("Ana", "IT"), ("Bo", "HR"), ("Cy", "IT"), ("Di", "HR"), ("Ed", "Sales")]
print("unsorted (wrong):", [(k, len(list(g))) for k, g in groupby(people, key=lambda p: p[1])])
people.sort(key=lambda p: p[1])
for dept, group in groupby(people, key=lambda p: p[1]):
    print(f"  {dept}: {[name for name, _ in group]}")
print("run-length encoding:", [(ch, len(list(g))) for ch, g in groupby("aaabccdddd")])


# ------------------------------------------------------------------
print("\n=== 11. itertools: product, permutations, combinations ===")
# ------------------------------------------------------------------
print("product:", list(product("AB", [1, 2])))
print("product repeat=3 (all 3-bit numbers):", ["".join(bits) for bits in product("01", repeat=3)])
print("permutations('ABC', 2):", ["".join(p) for p in permutations("ABC", 2)])
print("combinations('ABC', 2):", ["".join(c) for c in combinations("ABC", 2)])
sizes = ["S", "M"]
shirt_colors = ["red", "blue"]
print("all shirt variants:", [f"{c}-{s}" for c, s in product(shirt_colors, sizes)])


# ------------------------------------------------------------------
print("\n=== 12. itertools: accumulate, takewhile, dropwhile ===")
# ------------------------------------------------------------------
print("running total:", list(accumulate([1, 2, 3, 4])))
print("running max:", list(accumulate([3, 1, 4, 1, 5], max)))
print("running product:", list(accumulate([1, 2, 3, 4], operator.mul)))
balance_changes = [100, -20, -30, 50]
print("balance over time:", list(accumulate(balance_changes)))
print("takewhile <4:", list(takewhile(lambda x: x < 4, [1, 3, 5, 2])))
print("dropwhile <4:", list(dropwhile(lambda x: x < 4, [1, 3, 5, 2])))


# ------------------------------------------------------------------
print("\n=== 13. functools: reduce and partial ===")
# ------------------------------------------------------------------
print("reduce sum:", reduce(lambda acc, x: acc + x, [1, 2, 3, 4]))
print("reduce product:", reduce(operator.mul, [1, 2, 3, 4], 1))
print("reduce longest word:", reduce(lambda a, b: a if len(a) >= len(b) else b,
                                     ["hi", "python", "code"]))


def power(base, exponent):
    return base ** exponent


square = partial(power, exponent=2)
cube = partial(power, exponent=3)
from_binary = partial(int, base=2)
print("square(5):", square(5), "| cube(2):", cube(2), "| from_binary('1010'):", from_binary("1010"))


# ------------------------------------------------------------------
print("\n=== 14. functools: lru_cache and cache ===")
# ------------------------------------------------------------------
@lru_cache(maxsize=128)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print("fib(100):", fib(100))
print("cache info:", fib.cache_info())
fib.cache_clear()
print("after clear:", fib.cache_info())


@cache
def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


print("factorial(20):", factorial(20))
try:
    fib([1, 2])
except TypeError as e:
    print("TypeError:", e)


# ------------------------------------------------------------------
print("\n=== 15. functools: total_ordering ===")
# ------------------------------------------------------------------
@total_ordering
class Student:
    def __init__(self, name, grade):
        self.name, self.grade = name, grade

    def __eq__(self, other):
        return self.grade == other.grade

    def __lt__(self, other):
        return self.grade < other.grade

    def __repr__(self):
        return f"Student({self.name}, {self.grade})"


a, b = Student("A", 80), Student("B", 90)
print("a<b a<=b a>b a>=b:", a < b, a <= b, a > b, a >= b)
print("sorted:", sorted([b, a, Student("C", 70)]))

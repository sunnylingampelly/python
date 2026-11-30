"""
Day 29 - Exercises: Concurrency and performance
Write your code inside each function (replace `pass`).
Run:  python exercises.py
The file runs without errors even before you solve anything (results show None).
Everything runs under `if __name__ == "__main__":` (required for processes on Windows).
Solutions: solutions.py
"""

import asyncio
import functools
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


# Helpers you can use (do not change)
def fake_fetch(url: str) -> str:
    """Pretend network call: always takes 0.2 seconds."""
    time.sleep(0.2)
    return f"data from {url}"


def flaky_fetch(url: str) -> str:
    """Longer url -> slower. Urls containing 'bad' raise ConnectionError."""
    delay = len(url) / 100
    time.sleep(delay)
    if "bad" in url:
        raise ConnectionError("timeout")
    return url.upper()


# ---------------------------------------------------------------------------
# Exercise 1 (Easy) - Run a function in threads
# Start ONE thread per argument, join them all, and return the results in the
# SAME order as args_list. (Threads can't return values: let each thread write
# into its own position of a results list.)
#   run_in_threads(lambda x: x * 10, [1, 2, 3, 4])  -> [10, 20, 30, 40]
# ---------------------------------------------------------------------------
def run_in_threads(func, args_list: list) -> list:
    pass


# ---------------------------------------------------------------------------
# Exercise 2 (Easy) - Measure a call
# Return (result, seconds) using time.perf_counter().
#   measure(time.sleep, 0.2)  -> (None, 0.2...)   (we print it rounded: (None, 0.2))
# ---------------------------------------------------------------------------
def measure(func, *args) -> tuple:
    pass


# ---------------------------------------------------------------------------
# Exercise 3 (Easy) - A timing decorator with memory
# `timed` must return a wrapper that calls func and appends the elapsed time
# to a list stored on the wrapper: wrapper.timings
#   decorated = timed(slow_add)
#   [decorated(1, 2), decorated(3, 4), len(decorated.timings)]  -> [3, 7, 2]
# ---------------------------------------------------------------------------
def timed(func):
    pass


# ---------------------------------------------------------------------------
# Exercise 4 (Medium) - A thread-safe counter
# increment() must be safe when 8 threads call it 500 times each.
# Keep the slow "read, sleep(0), write" steps but protect them with a Lock.
#   Expected: 4000   (without the lock you would get a smaller number)
# ---------------------------------------------------------------------------
class SafeCounter:
    def __init__(self) -> None:
        self._value = 0

    def increment(self) -> None:
        value = self._value
        time.sleep(0)               # gives other threads a chance to run
        self._value = value + 1     # <- fix this method with a Lock

    @property
    def value(self) -> int:
        return self._value


# ---------------------------------------------------------------------------
# Exercise 5 (Medium) - Fetch many urls with a ThreadPoolExecutor
# Use pool.map with fake_fetch. 5 urls must take less than 0.5s in total
# (sequentially it would be 1.0s). Keep the order.
#   Expected: (['data from site0', ..., 'data from site4'], True)
# ---------------------------------------------------------------------------
def fetch_all(urls: list[str]) -> list[str]:
    pass


# ---------------------------------------------------------------------------
# Exercise 6 (Medium) - submit + as_completed
# Call flaky_fetch for every url in a ThreadPoolExecutor. Return a tuple:
#   (list of urls in the order they FINISHED,
#    dict {url: result or "error: <message>"})
#   fetch_report(["a.io", "bad.dev.io", "abc.io", "abcdefghijk.io"])
#   Expected: (['a.io', 'abc.io', 'bad.dev.io', 'abcdefghijk.io'],
#              {'a.io': 'A.IO', 'abc.io': 'ABC.IO', 'bad.dev.io': 'error: timeout',
#               'abcdefghijk.io': 'ABCDEFGHIJK.IO'})
# ---------------------------------------------------------------------------
def fetch_report(urls: list[str]) -> tuple:
    pass


# ---------------------------------------------------------------------------
# Exercise 7 (Medium) - CPU work with processes
# sum_squares(start, end) returns sum of i*i for start <= i < end (done for you).
# Write parallel_sum_of_squares(n, chunks) that splits range(0, n) into
# `chunks` parts and sums them in a ProcessPoolExecutor.
# (The worker must be a TOP-LEVEL function - that's why sum_squares is here.)
#   parallel_sum_of_squares(3_000_000, 4) == sum_squares(0, 3_000_000)  -> True
# ---------------------------------------------------------------------------
def sum_squares(start: int, end: int) -> int:
    return sum(i * i for i in range(start, end))


def parallel_sum_of_squares(n: int, chunks: int = 4) -> int:
    pass


# ---------------------------------------------------------------------------
# Exercise 8 (Medium) - asyncio.gather
# prepare() is done. make_breakfast() must prepare coffee (0.3s), toast (0.2s)
# and eggs (0.4s) CONCURRENTLY and return the list of results.
# Total time must be < 0.6s (sequential would be 0.9s).
#   Expected: (['coffee ready', 'toast ready', 'eggs ready'], True)
# ---------------------------------------------------------------------------
async def prepare(item: str, seconds: float) -> str:
    await asyncio.sleep(seconds)
    return f"{item} ready"


async def make_breakfast() -> list[str]:
    pass


# ---------------------------------------------------------------------------
# Exercise 9 (Medium) - Limit concurrency with a Semaphore + TaskGroup
# "Download" every url (await asyncio.sleep(0.1); size = len(url)), but never
# more than `limit` at the same time. Return (results sorted by url,
# the maximum number of downloads that were active at the same time).
#   asyncio.run(download_all([f"u{i}" for i in range(7)], 3))
#   Expected: ({'u0': 2, 'u1': 2, 'u2': 2, 'u3': 2, 'u4': 2, 'u5': 2, 'u6': 2}, 3)
# ---------------------------------------------------------------------------
async def download_all(urls: list[str], limit: int) -> tuple:
    pass


# ---------------------------------------------------------------------------
# Exercise 10 (Medium) - Timeouts
# Wait asyncio.sleep(delay) but give up after `timeout` seconds.
# Return "ok" or "timeout". (Use asyncio.wait_for and catch TimeoutError.)
#   [fetch_with_timeout(0.1, 0.5), fetch_with_timeout(1, 0.1)]  -> ['ok', 'timeout']
# ---------------------------------------------------------------------------
async def fetch_with_timeout(delay: float, timeout: float) -> str:
    pass


# ---------------------------------------------------------------------------
# Exercise 11 (Hard) - Optimize, then prove it
# slow_common is correct but slow. Write fast_common (same result, same order)
# using a set. Then compare_common() must return
#   (results_are_equal, fast_is_more_than_5x_faster)
#   Expected: (True, True)
# ---------------------------------------------------------------------------
def slow_common(a: list[int], b: list[int]) -> list[int]:
    return [x for x in a if x in b]


def fast_common(a: list[int], b: list[int]) -> list[int]:
    pass


def compare_common() -> tuple:
    # use a = list(range(0, 6000, 2)), b = list(range(0, 6000, 3)) and measure()
    pass


# ---------------------------------------------------------------------------
# Exercise 12 (Hard, mini-challenge) - Async kitchen pipeline
# Use an asyncio.Queue. A producer puts orders 1..n_orders in the queue;
# n_workers worker tasks take orders, "cook" each one (await asyncio.sleep(0.05))
# and append "order-<n>" to a list. Stop the workers with a None "poison pill".
# Return (list of finished orders sorted by number, elapsed seconds).
# With 9 orders and 3 workers, elapsed must be < 9 * 0.05.
#   Expected: (['order-1', 'order-2', ..., 'order-9'], True)
# ---------------------------------------------------------------------------
async def order_pipeline(n_orders: int, n_workers: int = 3) -> tuple:
    pass


# ---------------------------------------------------------------------------
# Test runner - do not change.
# ---------------------------------------------------------------------------
def show(label, func, *args):
    try:
        print(f"{label}: {func(*args)!r}")
    except Exception as e:
        print(f"{label}: ERROR -> {type(e).__name__}: {e}")


if __name__ == "__main__":
    show("Ex1 ", run_in_threads, lambda x: x * 10, [1, 2, 3, 4])
    show("Ex2 ", lambda: (lambda r: (r[0], round(r[1], 1)) if r else None)(measure(time.sleep, 0.2)))

    def slow_add(a, b):
        time.sleep(0.05)
        return a + b

    decorated = timed(slow_add)
    if decorated:
        show("Ex3 ", lambda: [decorated(1, 2), decorated(3, 4), len(getattr(decorated, "timings", []))])
    else:
        print("Ex3 : None")

    def ex4():
        c = SafeCounter()
        threads = [threading.Thread(target=lambda: [c.increment() for _ in range(500)]) for _ in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        return c.value
    show("Ex4 ", ex4)

    show("Ex5 ", lambda: (lambda r: (r[0], r[1] < 0.5) if r[0] is not None else None)(
        measure(fetch_all, [f"site{i}" for i in range(5)]) or (None, 0)))
    show("Ex6 ", fetch_report, ["a.io", "bad.dev.io", "abc.io", "abcdefghijk.io"])

    def ex7():
        n = 3_000_000
        result = parallel_sum_of_squares(n, 4)
        return None if result is None else result == sum_squares(0, n)
    show("Ex7 ", ex7)

    def ex8():
        start = time.perf_counter()
        result = asyncio.run(make_breakfast())
        return None if result is None else (result, time.perf_counter() - start < 0.6)
    show("Ex8 ", ex8)
    show("Ex9 ", lambda: asyncio.run(download_all([f"u{i}" for i in range(7)], 3)))
    show("Ex10", lambda: [asyncio.run(fetch_with_timeout(0.1, 0.5)), asyncio.run(fetch_with_timeout(1, 0.1))])
    show("Ex11", compare_common)

    def ex12():
        result = asyncio.run(order_pipeline(9, 3))
        if not result:
            return None
        orders, elapsed = result
        return orders, elapsed < 9 * 0.05
    show("Ex12", ex12)

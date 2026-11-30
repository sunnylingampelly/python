"""
Day 29 - Solutions: Concurrency and performance
Run:  python solutions.py     (a few seconds)
Try the exercises yourself first!
Everything runs under `if __name__ == "__main__":` (required for processes on Windows).
"""

import asyncio
import functools
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


# Helpers shared with exercises.py
def fake_fetch(url: str) -> str:
    time.sleep(0.2)
    return f"data from {url}"


def flaky_fetch(url: str) -> str:
    delay = len(url) / 100          # longer url -> slower
    time.sleep(delay)
    if "bad" in url:
        raise ConnectionError("timeout")
    return url.upper()


# Exercise 1 - one thread per argument; each thread writes into its own slot.
def run_in_threads(func, args_list: list) -> list:
    results = [None] * len(args_list)

    def runner(index: int, arg) -> None:
        results[index] = func(arg)          # different index -> no race condition

    threads = [threading.Thread(target=runner, args=(i, a)) for i, a in enumerate(args_list)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return results


# Exercise 2 - perf_counter before and after.
def measure(func, *args) -> tuple:
    start = time.perf_counter()
    result = func(*args)
    return result, time.perf_counter() - start


# Exercise 3 - a decorator that stores timings on the wrapper function itself.
def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:                              # record time even if func raises
            wrapper.timings.append(time.perf_counter() - start)
    wrapper.timings = []
    return wrapper


# Exercise 4 - the Lock protects the read-modify-write.
class SafeCounter:
    def __init__(self) -> None:
        self._value = 0
        self._lock = threading.Lock()

    def increment(self) -> None:
        with self._lock:
            value = self._value
            time.sleep(0)                     # (makes races likely without the lock)
            self._value = value + 1

    @property
    def value(self) -> int:
        with self._lock:
            return self._value


# Exercise 5 - pool.map keeps the input order.
def fetch_all(urls: list[str]) -> list[str]:
    with ThreadPoolExecutor(max_workers=max(1, len(urls))) as pool:
        return list(pool.map(fake_fetch, urls))


# Exercise 6 - submit everything, then handle results in completion order.
def fetch_report(urls: list[str]) -> tuple[list[str], dict[str, str]]:
    order: list[str] = []
    results: dict[str, str] = {}
    with ThreadPoolExecutor(max_workers=len(urls)) as pool:
        futures = {pool.submit(flaky_fetch, u): u for u in urls}
        for future in as_completed(futures):
            url = futures[future]
            order.append(url)
            try:
                results[url] = future.result()
            except ConnectionError as e:
                results[url] = f"error: {e}"
    return order, results


# Exercise 7 - top-level worker (picklable) + chunking.
def sum_squares(start: int, end: int) -> int:
    return sum(i * i for i in range(start, end))


def parallel_sum_of_squares(n: int, chunks: int = 4) -> int:
    size = n // chunks
    starts = [i * size for i in range(chunks)]
    ends = [s + size for s in starts]
    ends[-1] = n                               # last chunk takes the remainder
    with ProcessPoolExecutor(max_workers=chunks) as pool:
        return sum(pool.map(sum_squares, starts, ends))


# Exercise 8 - gather runs the three coroutines concurrently.
async def prepare(item: str, seconds: float) -> str:
    await asyncio.sleep(seconds)
    return f"{item} ready"


async def make_breakfast() -> list[str]:
    return await asyncio.gather(
        prepare("coffee", 0.3), prepare("toast", 0.2), prepare("eggs", 0.4)
    )


# Exercise 9 - Semaphore limits concurrency; track how many are active.
async def download_all(urls: list[str], limit: int) -> tuple[dict[str, int], int]:
    sem = asyncio.Semaphore(limit)
    active = 0
    max_active = 0
    results: dict[str, int] = {}

    async def download(url: str) -> None:
        nonlocal active, max_active
        async with sem:
            active += 1
            max_active = max(max_active, active)
            await asyncio.sleep(0.1)
            results[url] = len(url)
            active -= 1

    async with asyncio.TaskGroup() as tg:
        for url in urls:
            tg.create_task(download(url))
    return dict(sorted(results.items())), max_active


# Exercise 10 - wait_for cancels the slow coroutine and raises TimeoutError.
async def fetch_with_timeout(delay: float, timeout: float) -> str:
    try:
        await asyncio.wait_for(asyncio.sleep(delay), timeout=timeout)
        return "ok"
    except TimeoutError:
        return "timeout"


# Exercise 11 - set lookups are O(1); keep the order of `a`.
def slow_common(a: list[int], b: list[int]) -> list[int]:
    return [x for x in a if x in b]          # `in list` -> O(len(b)) each time


def fast_common(a: list[int], b: list[int]) -> list[int]:
    b_set = set(b)
    return [x for x in a if x in b_set]


def compare_common() -> tuple[bool, bool]:
    a = list(range(0, 6000, 2))
    b = list(range(0, 6000, 3))
    slow_result, t_slow = measure(slow_common, a, b)
    fast_result, t_fast = measure(fast_common, a, b)
    return slow_result == fast_result, t_slow > 5 * t_fast


# Exercise 12 - asyncio.Queue: one producer, three workers, stop with None.
async def order_pipeline(n_orders: int, n_workers: int = 3) -> tuple[list[str], float]:
    q: asyncio.Queue = asyncio.Queue()
    done: list[str] = []
    start = time.perf_counter()

    async def worker(name: str) -> None:
        while True:
            order = await q.get()
            if order is None:
                q.task_done()
                return
            await asyncio.sleep(0.05)          # "cook" the order
            done.append(f"order-{order}")
            q.task_done()

    async with asyncio.TaskGroup() as tg:
        for i in range(n_workers):
            tg.create_task(worker(f"w{i}"))
        for order in range(1, n_orders + 1):    # producer
            await q.put(order)
        for _ in range(n_workers):
            await q.put(None)
    elapsed = time.perf_counter() - start
    return sorted(done, key=lambda s: int(s.split("-")[1])), elapsed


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

    def ex4():
        c = SafeCounter()
        threads = [threading.Thread(target=lambda: [c.increment() for _ in range(500)]) for _ in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        return c.value
    show("Ex4 ", ex4)

    def ex5():
        result, seconds = measure(fetch_all, [f"site{i}" for i in range(5)])
        return result, seconds < 0.5
    show("Ex5 ", ex5)
    show("Ex6 ", fetch_report, ["a.io", "bad.dev.io", "abc.io", "abcdefghijk.io"])

    def ex7():
        n = 3_000_000
        return parallel_sum_of_squares(n, 4) == sum_squares(0, n)
    show("Ex7 ", ex7)

    def ex8():
        result, seconds = measure(asyncio.run, make_breakfast())
        return result, seconds < 0.6
    show("Ex8 ", ex8)
    show("Ex9 ", lambda: asyncio.run(download_all([f"u{i}" for i in range(7)], 3)))
    show("Ex10", lambda: [asyncio.run(fetch_with_timeout(0.1, 0.5)), asyncio.run(fetch_with_timeout(1, 0.1))])
    show("Ex11", compare_common)

    def ex12():
        result = asyncio.run(order_pipeline(9, 3))
        if not result:
            return None
        orders, elapsed = result
        return orders, elapsed < 9 * 0.05      # faster than doing them one by one
    show("Ex12", ex12)

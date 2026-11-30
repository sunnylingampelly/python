"""
Day 29 - Concurrency and performance
Run:  python examples.py      (takes about 10-15 seconds)

IMPORTANT (Windows): everything that starts processes must be inside
`if __name__ == "__main__":` - see the bottom of this file.
Worker functions for processes are defined at the TOP LEVEL so they can be pickled.
"""

import asyncio
import cProfile
import functools
import io
import multiprocessing as mp
import pstats
import queue
import sys
import threading
import time
import timeit
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


# ---------------------------------------------------------------------------
# Helper functions (top level -> usable by processes too)
# ---------------------------------------------------------------------------
def timed(func):
    """Decorator: print how long a function took (Day 22 + perf_counter)."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"   [{func.__name__} took {time.perf_counter() - start:.2f}s]")
        return result
    return wrapper


def fake_download(url: str, seconds: float = 0.5) -> str:
    """I/O-bound: just waits, like a network request."""
    time.sleep(seconds)
    return f"<html of {url}>"


def count_primes(limit: int) -> int:
    """CPU-bound: count primes below `limit` by trial division (slow on purpose)."""
    count = 0
    for n in range(2, limit):
        for d in range(2, int(n ** 0.5) + 1):
            if n % d == 0:
                break
        else:
            count += 1
    return count


def square(n: int) -> int:
    return n * n


# ---------------------------------------------------------------------------
# 1. Sequential vs threads for I/O-bound work
# ---------------------------------------------------------------------------
def demo_threads_basic() -> None:
    print("\n=== 1. threading.Thread: start and join ===")

    def worker(name: str, seconds: float) -> None:
        print(f"   start {name}")
        time.sleep(seconds)
        print(f"   done  {name}")

    start = time.perf_counter()
    threads = [threading.Thread(target=worker, args=(f"file{i}", 0.5)) for i in range(1, 4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()              # wait for all of them
    print(f"   3 downloads of 0.5s each took {time.perf_counter() - start:.2f}s (not 1.5s)")
    print("   active threads now:", threading.active_count(), "| main thread:", threading.current_thread().name)


# ---------------------------------------------------------------------------
# 2. Race condition and Lock
# ---------------------------------------------------------------------------
counter = 0
counter_lock = threading.Lock()


def unsafe_increment(times: int) -> None:
    global counter
    for _ in range(times):
        value = counter       # read
        time.sleep(0)         # let another thread run here (makes the bug visible)
        counter = value + 1   # write -> may overwrite another thread's update!


def safe_increment(times: int) -> None:
    global counter
    for _ in range(times):
        with counter_lock:    # only one thread at a time in here
            value = counter
            time.sleep(0)
            counter = value + 1


def demo_race_condition() -> None:
    global counter
    print("\n=== 2. Race condition and Lock ===")
    for label, func in [("WITHOUT lock", unsafe_increment), ("WITH lock   ", safe_increment)]:
        counter = 0
        threads = [threading.Thread(target=func, args=(1000,)) for _ in range(4)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        print(f"   {label}: expected 4000, got {counter}")


# ---------------------------------------------------------------------------
# 3. Producer / consumer with queue.Queue (thread-safe)
# ---------------------------------------------------------------------------
def demo_queue() -> None:
    print("\n=== 3. queue.Queue: producer / consumer ===")
    jobs: queue.Queue = queue.Queue()
    results: list[str] = []
    results_lock = threading.Lock()

    def consumer(worker_id: int) -> None:
        while True:
            item = jobs.get()
            if item is None:          # "poison pill" = stop signal
                jobs.task_done()
                break
            time.sleep(0.1)           # pretend to work
            with results_lock:
                results.append(f"w{worker_id}:{item}")
            jobs.task_done()

    workers = [threading.Thread(target=consumer, args=(i,), daemon=True) for i in range(3)]
    for w in workers:
        w.start()
    for item in ["a", "b", "c", "d", "e", "f"]:   # producer
        jobs.put(item)
    for _ in workers:
        jobs.put(None)
    jobs.join()                                    # wait until every item is processed
    print("   processed:", sorted(results, key=lambda r: r[-1]))


# ---------------------------------------------------------------------------
# 4. ThreadPoolExecutor: map and submit/as_completed
# ---------------------------------------------------------------------------
@timed
def download_sequential(urls: list[str]) -> list[str]:
    return [fake_download(u, 0.3) for u in urls]


@timed
def download_with_pool(urls: list[str]) -> list[str]:
    with ThreadPoolExecutor(max_workers=len(urls)) as pool:
        return list(pool.map(fake_download, urls, [0.3] * len(urls)))


def unreliable_download(url: str) -> str:
    delay = {"a.com": 0.4, "b.com": 0.1, "c.com": 0.25, "bad.com": 0.15}[url]
    time.sleep(delay)
    if url == "bad.com":
        raise ConnectionError("server not responding")
    return f"{url} OK after {delay}s"


def demo_thread_pool() -> None:
    print("\n=== 4. ThreadPoolExecutor ===")
    urls = [f"https://site{i}.com" for i in range(6)]
    seq = download_sequential(urls)
    par = download_with_pool(urls)
    print("   same results, same order?", seq == par)

    print("   submit + as_completed (fastest first, errors handled one by one):")
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(unreliable_download, u): u for u in ["a.com", "b.com", "c.com", "bad.com"]}
        for future in as_completed(futures):
            url = futures[future]
            try:
                print(f"     {url:8} -> {future.result()}")
            except ConnectionError as e:
                print(f"     {url:8} -> FAILED: {e}")


# ---------------------------------------------------------------------------
# 5. CPU-bound: sequential vs threads vs processes
# ---------------------------------------------------------------------------
def demo_cpu_bound() -> None:
    print("\n=== 5. CPU-bound: threads don't help (GIL), processes do ===")
    gil = getattr(sys, "_is_gil_enabled", lambda: True)()
    print("   CPU cores:", mp.cpu_count(), "| GIL enabled:", gil)
    jobs = [300_000] * 4

    start = time.perf_counter()
    seq = [count_primes(n) for n in jobs]
    t_seq = time.perf_counter() - start

    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        thr = list(pool.map(count_primes, jobs))
    t_thr = time.perf_counter() - start

    start = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as pool:
        prc = list(pool.map(count_primes, jobs))
    t_prc = time.perf_counter() - start

    print(f"   results equal: {seq == thr == prc} (each = {seq[0]} primes)")
    print(f"   sequential : {t_seq:.2f}s")
    print(f"   4 threads  : {t_thr:.2f}s   <- about the same (GIL)" if gil else f"   4 threads  : {t_thr:.2f}s")
    verdict = "faster: real parallel work" if t_prc < t_seq else "slower: start-up cost is bigger than the work"
    print(f"   4 processes: {t_prc:.2f}s   <- {verdict}")


# ---------------------------------------------------------------------------
# 6. multiprocessing basics
# ---------------------------------------------------------------------------
def demo_multiprocessing() -> None:
    print("\n=== 6. multiprocessing.Pool and Process ===")
    with mp.Pool(processes=2) as pool:
        print("   pool.map(square, range(10)):", pool.map(square, range(10)))
    p = mp.Process(target=square, args=(5,))
    p.start()
    p.join()
    print("   Process finished with exit code:", p.exitcode)
    print("   (On Windows this only works because of if __name__ == '__main__':)")


# ---------------------------------------------------------------------------
# 7-10. asyncio
# ---------------------------------------------------------------------------
async def async_download(name: str, seconds: float) -> str:
    print(f"   start {name}")
    await asyncio.sleep(seconds)      # waits WITHOUT blocking other tasks
    print(f"   done  {name}")
    return f"{name} ({seconds}s)"


async def demo_gather() -> None:
    print("\n=== 7. asyncio: async/await and gather ===")
    coro = async_download("x", 0)
    print("   calling an async function gives:", type(coro).__name__, "(it has not run yet)")
    await coro                        # now it runs
    start = time.perf_counter()
    results = await asyncio.gather(
        async_download("a", 0.5), async_download("b", 1.0), async_download("c", 0.5)
    )
    print("   results:", results)
    print(f"   total {time.perf_counter() - start:.2f}s (the longest task), not 2.0s")


async def demo_blocking_vs_async() -> None:
    print("\n=== 8. asyncio.sleep vs time.sleep ===")

    async def good(i: int) -> None:
        await asyncio.sleep(0.3)

    async def bad(i: int) -> None:
        time.sleep(0.3)               # BLOCKS the event loop - never do this

    for label, func in [("await asyncio.sleep", good), ("time.sleep (blocking)", bad)]:
        start = time.perf_counter()
        await asyncio.gather(*(func(i) for i in range(3)))
        print(f"   3 tasks with {label:22}: {time.perf_counter() - start:.2f}s")

    start = time.perf_counter()
    await asyncio.gather(*(asyncio.to_thread(time.sleep, 0.3) for _ in range(3)))
    print(f"   blocking calls moved with asyncio.to_thread: {time.perf_counter() - start:.2f}s")


async def demo_taskgroup() -> None:
    print("\n=== 9. TaskGroup, timeouts and errors ===")
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(async_download("tg-1", 0.2))
        t2 = tg.create_task(async_download("tg-2", 0.4))
    print("   all done:", t1.result(), "|", t2.result())

    try:
        await asyncio.wait_for(asyncio.sleep(5), timeout=0.2)
    except TimeoutError:
        print("   wait_for: gave up after 0.2s -> TimeoutError")

    async def failing() -> None:
        await asyncio.sleep(0.1)
        raise ValueError("bad data")

    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(asyncio.sleep(1))      # will be CANCELLED when the other fails
            tg.create_task(failing())
    except* ValueError as eg:                     # except* catches inside an ExceptionGroup
        print("   TaskGroup cancelled the rest; caught:", [str(e) for e in eg.exceptions])


async def simulated_fetch(url: str, sem: asyncio.Semaphore, log: list[str]) -> dict:
    async with sem:                                # max N at the same time
        log.append(f"get {url}")
        await asyncio.sleep(0.2 + 0.05 * (len(url) % 3))
        return {"url": url, "size": len(url) * 100}


async def demo_async_downloads() -> None:
    print("\n=== 10. Simulated downloads with a Semaphore (max 3 at once) ===")
    urls = [f"https://example.com/page/{i}" for i in range(9)]
    sem = asyncio.Semaphore(3)
    log: list[str] = []
    start = time.perf_counter()
    pages = await asyncio.gather(*(simulated_fetch(u, sem, log) for u in urls))
    print(f"   downloaded {len(pages)} pages, total size {sum(p['size'] for p in pages)}, "
          f"in {time.perf_counter() - start:.2f}s")
    print("   (9 pages, 3 at a time, ~0.2-0.3s each -> about 3 rounds)")


async def async_main() -> None:
    await demo_gather()
    await demo_blocking_vs_async()
    await demo_taskgroup()
    await demo_async_downloads()


# ---------------------------------------------------------------------------
# 11-13. Measuring and optimizing
# ---------------------------------------------------------------------------
def demo_measuring() -> None:
    print("\n=== 11. time.perf_counter and timeit ===")
    start = time.perf_counter()
    total = sum(range(5_000_000))
    print(f"   sum(range(5M)) = {total} in {time.perf_counter() - start:.3f}s")

    n = 2000
    loop = timeit.timeit("r = []\nfor x in range(1000):\n    r.append(x * 2)", number=n)
    comp = timeit.timeit("[x * 2 for x in range(1000)]", number=n)
    print(f"   for-loop + append : {loop:.3f}s for {n} runs")
    print(f"   list comprehension: {comp:.3f}s for {n} runs")


def slow_function() -> int:
    total = 0
    for i in range(200):
        total += helper_square_sum(i)
    return total


def helper_square_sum(n: int) -> int:
    return sum(x * x for x in range(n * 10))


def demo_cprofile() -> None:
    print("\n=== 12. cProfile: where does the time go? ===")
    profiler = cProfile.Profile()
    profiler.enable()
    slow_function()
    profiler.disable()
    out = io.StringIO()
    stats = pstats.Stats(profiler, stream=out).strip_dirs().sort_stats("cumulative")
    stats.print_stats(5)                         # top 5 lines
    lines = [ln for ln in out.getvalue().splitlines() if ln.strip()]
    for ln in lines[:12]:
        print("   " + ln[:110])


def demo_optimizations() -> None:
    print("\n=== 13. Simple optimizations ===")
    big_list = list(range(50_000))
    big_set = set(big_list)
    t_list = timeit.timeit(lambda: 49_999 in big_list, number=300)
    t_set = timeit.timeit(lambda: 49_999 in big_set, number=300)
    print(f"   'in' list: {t_list:.4f}s | 'in' set: {t_set:.6f}s  -> use sets for lookups")

    def concat_plus() -> str:
        s = ""
        for i in range(5000):
            s += str(i)
        return s

    def concat_join() -> str:
        return "".join(str(i) for i in range(5000))

    print(f"   += strings: {timeit.timeit(concat_plus, number=50):.4f}s | "
          f"join: {timeit.timeit(concat_join, number=50):.4f}s")

    def fib(n: int) -> int:
        return n if n < 2 else fib(n - 1) + fib(n - 2)

    @functools.lru_cache(maxsize=None)
    def fib_cached(n: int) -> int:
        return n if n < 2 else fib_cached(n - 1) + fib_cached(n - 2)

    start = time.perf_counter()
    fib(24)
    t_plain = time.perf_counter() - start
    start = time.perf_counter()
    fib_cached(24)
    t_cached = time.perf_counter() - start
    print(f"   fib(24) plain: {t_plain:.4f}s | with lru_cache: {t_cached:.6f}s")

    numbers = list(range(1_000_000))
    start = time.perf_counter()
    total = 0
    for x in numbers:
        total += x
    t_loop = time.perf_counter() - start
    start = time.perf_counter()
    total2 = sum(numbers)
    t_builtin = time.perf_counter() - start
    print(f"   manual loop sum: {t_loop:.4f}s | built-in sum(): {t_builtin:.4f}s | equal: {total == total2}")


def demo_choosing() -> None:
    print("\n=== 14. Choosing the right tool ===")
    table = [
        ("Download 200 web pages (requests)", "I/O-bound", "ThreadPoolExecutor"),
        ("Chat server with 10,000 clients", "I/O-bound", "asyncio"),
        ("Resize 500 photos in pure Python", "CPU-bound", "ProcessPoolExecutor"),
        ("Sum a column of 10M numbers", "CPU-bound", "NumPy / pandas (vectorized)"),
        ("Read 3 small config files", "tiny", "nothing - keep it simple!"),
    ]
    for task, kind, tool in table:
        print(f"   {task:38} {kind:10} -> {tool}")


# ---------------------------------------------------------------------------
# MAIN - required on Windows because processes re-import this file
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    total_start = time.perf_counter()
    demo_threads_basic()
    demo_race_condition()
    demo_queue()
    demo_thread_pool()
    demo_cpu_bound()
    demo_multiprocessing()
    asyncio.run(async_main())
    demo_measuring()
    demo_cprofile()
    demo_optimizations()
    demo_choosing()
    print(f"\nDone! Whole file took {time.perf_counter() - total_start:.1f}s.")

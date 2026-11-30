# Day 29 — Concurrency and Performance

**Date:** Tuesday 29 Dec 2026 · **Time:** ~3 hours

## 🎯 Today's goals
- Understand **concurrency vs parallelism**, and **CPU-bound vs I/O-bound** work
- Understand the **GIL** (and the new free-threaded Python builds)
- Use `threading`: `Thread`, `start`, `join`, `Lock`, and see a **race condition**
- Use `concurrent.futures`: `ThreadPoolExecutor`, `ProcessPoolExecutor`, `map`, `submit`, `as_completed`
- Use `multiprocessing` — and know why Windows needs `if __name__ == "__main__":`
- Use `asyncio`: `async` / `await`, `asyncio.run`, `gather`, `TaskGroup`, `asyncio.sleep`
- Choose the right tool for a problem
- Measure speed with `time.perf_counter`, `timeit` and `cProfile`, and apply simple optimizations

---

## 1. Why concurrency?

Normally Python does **one thing at a time**, line by line. Often your program is just **waiting**:
for a web page, a file, a database. Concurrency lets it do other useful work while it waits.

> **Analogy — cooking dinner:**
> - **Sequential:** boil water (wait 10 min doing nothing), then cut vegetables, then fry.
> - **Concurrent:** start the water, and **while it heats** cut the vegetables. One cook, switching tasks.
> - **Parallel:** two cooks working at the same time in the kitchen.

| Word | Meaning |
|---|---|
| **Concurrency** | dealing with many tasks by **switching** between them (one cook) |
| **Parallelism** | doing many tasks **at exactly the same time** on several CPU cores (many cooks) |

## 2. CPU-bound vs I/O-bound

| | **I/O-bound** | **CPU-bound** |
|---|---|---|
| Time spent... | **waiting** (network, disk, database, user) | **calculating** |
| Examples | downloading 100 web pages, calling APIs, reading many files | resizing images, prime numbers, data crunching, encryption |
| CPU usage | low | 100% |
| Best tool | **threads** or **asyncio** | **processes** (multiprocessing) |

**How to tell?** Ask: "If I had a 10× faster CPU, would this be 10× faster?" Yes → CPU-bound. No (it is waiting) → I/O-bound.

## 3. The GIL (Global Interpreter Lock)

In standard CPython, the **GIL** is a lock that allows **only one thread to run Python code at a time**.

> **Analogy:** a kitchen with many cooks but only **one knife**. Cooks can still wait for the oven at the same time,
> but only one can cut at any moment.

Consequences:
- **Threads do NOT make CPU-bound Python code faster** (only one runs Python at a time).
- **Threads DO help I/O-bound code**: while one thread waits for the network, the GIL is released and another runs.
- For CPU-bound work use **processes**: each process has its own Python interpreter and its own GIL → real parallelism.

🆕 **Free-threaded Python:** since Python 3.13 there is an optional build **without the GIL** (`python3.13t`,
official/supported from 3.14). There, threads can run Python code in parallel. It is still new; the normal build you
installed has the GIL. Check with:

```python
import sys
print(sys._is_gil_enabled())     # True on the normal build (available in 3.13+)
```

---

## 4. `threading`

```python
import threading
import time

def download(name: str, seconds: float) -> None:
    print(f"start {name}")
    time.sleep(seconds)          # pretend to wait for the network
    print(f"done  {name}")

t1 = threading.Thread(target=download, args=("file1", 1))
t2 = threading.Thread(target=download, args=("file2", 1))
t1.start(); t2.start()           # both start now
t1.join(); t2.join()             # wait until both are finished
# start file1
# start file2
# done  file1
# done  file2         -> total ~1 second, not 2!
```

- `start()` → begin running the function in a new thread.
- `join()` → wait for the thread to finish. **Always join** threads you started.
- `daemon=True` → thread is killed automatically when the main program ends (for background helpers).
- Threads **can't return values** directly — use a shared list/dict (with a lock), a `queue.Queue`, or better: `ThreadPoolExecutor`.

### Race conditions and `Lock`

Threads share memory. If two threads change the same variable at the same time, updates can get **lost**.

```python
counter = 0

def add_many():
    global counter
    for _ in range(100_000):
        value = counter        # 1. read
        value += 1             # 2. change
        counter = value        # 3. write   <- another thread may have written in between!
```

With 4 threads you expect 400,000 but may get less, e.g. `231,544`. This bug is a **race condition**:
the result depends on the timing. It is hard to find because it does not happen every time.

Fix: a **Lock** — only one thread at a time may enter the "critical section":

```python
lock = threading.Lock()

def add_many_safe():
    global counter
    for _ in range(100_000):
        with lock:             # acquire ... release automatically
            counter += 1
# always 400000
```

> **Analogy:** a lock is the key of a bathroom with one toilet. Whoever has the key goes in; others wait.

⚠️ Too many locks → slow; two threads waiting for each other's locks → **deadlock** (both wait forever).
Best design: **share as little as possible**. Pass data in, return results out (executors and queues do this for you).

`queue.Queue` is a thread-safe queue — the classic way to send work between threads (producer/consumer).

---

## 5. `concurrent.futures` — the easy, modern API

Instead of creating threads by hand, use a **pool** of workers. Same API for threads and processes!

```python
from concurrent.futures import ThreadPoolExecutor
import time

def fetch(url: str) -> str:
    time.sleep(1)                       # simulate network wait
    return f"content of {url}"

urls = [f"https://site{i}.com" for i in range(5)]

with ThreadPoolExecutor(max_workers=5) as pool:
    results = list(pool.map(fetch, urls))     # like map(), but in parallel; keeps the ORDER
# ~1 second instead of 5
```

**`submit` + `as_completed`** — get each result **as soon as it is ready**:

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

with ThreadPoolExecutor(max_workers=5) as pool:
    futures = {pool.submit(fetch, url): url for url in urls}   # Future -> url
    for future in as_completed(futures):                        # fastest first
        url = futures[future]
        try:
            print(url, "->", future.result())                   # result() re-raises errors
        except Exception as e:
            print(url, "failed:", e)
```

A **Future** is a "promise" of a result that will exist later. `future.result()` waits for it.

### `ProcessPoolExecutor` for CPU-bound work

```python
from concurrent.futures import ProcessPoolExecutor

def count_primes(limit: int) -> int:
    ...  # heavy math

if __name__ == "__main__":                      # REQUIRED on Windows (and macOS)!
    with ProcessPoolExecutor() as pool:         # default: one worker per CPU core
        results = list(pool.map(count_primes, [50_000] * 8))
```

Rules for processes:
- The function and its arguments must be **picklable** (defined at the **top level** of a module; no lambdas).
- Starting processes costs time (~0.1 s each on Windows) and data must be copied between them →
  only worth it for **big** chunks of CPU work.

## 6. `multiprocessing` and `if __name__ == "__main__":`

```python
import multiprocessing as mp

def square(n: int) -> int:
    return n * n

if __name__ == "__main__":
    with mp.Pool(processes=4) as pool:
        print(pool.map(square, range(10)))    # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
    p = mp.Process(target=square, args=(5,))
    p.start(); p.join()
    print(mp.cpu_count())                     # e.g. 8
```

**Why the guard on Windows?** Windows **starts each new process by importing your file again** ("spawn").
Without `if __name__ == "__main__":` the new process would run the top-level code again, create new processes,
which import the file again… → endless processes / `RuntimeError`. With the guard, the code inside only runs in the
original program.

> 💡 Today `concurrent.futures.ProcessPoolExecutor` is usually nicer than `multiprocessing.Pool`. Same idea.

---

## 7. `asyncio` — one thread, many tasks

`asyncio` runs many I/O tasks in **one thread** using an **event loop**. Each task says "I'm waiting now" with
`await`, and the loop runs another task meanwhile.

> **Analogy:** one waiter serving 20 tables. After taking an order, he doesn't stand in the kitchen waiting — he goes
> to the next table, and comes back when the food is ready.

```python
import asyncio

async def download(name: str, seconds: float) -> str:   # "async def" = coroutine function
    print(f"start {name}")
    await asyncio.sleep(seconds)                         # wait WITHOUT blocking the loop
    print(f"done  {name}")
    return f"{name} ({seconds}s)"

async def main() -> None:
    results = await asyncio.gather(                      # run them concurrently
        download("a", 1), download("b", 2), download("c", 1),
    )
    print(results)        # ['a (1s)', 'b (2s)', 'c (1s)']  -> in the order you passed them

asyncio.run(main())       # start the event loop; total ~2 s, not 4 s
```

Key words:
- `async def f()` → defines a **coroutine function**. Calling `f()` does **not** run it; it creates a coroutine object.
- `await x` → run `x` and wait for its result, letting other tasks run meanwhile. Only allowed **inside** `async def`.
- `asyncio.run(main())` → the entry point: starts the loop, runs `main`, closes the loop.
- `asyncio.gather(*coros)` → run several concurrently, get a list of results.
- `asyncio.create_task(coro)` → start a coroutine in the background now.
- `asyncio.wait_for(coro, timeout=2)` → cancel if too slow (`TimeoutError`).

### `asyncio.sleep` vs `time.sleep` ⚠️

```python
async def bad():
    time.sleep(1)            # ❌ BLOCKS the whole event loop: nobody else can run!

async def good():
    await asyncio.sleep(1)   # ✅ gives control back to the loop
```

The same applies to any blocking call (`requests.get`, heavy calculations). In async code use async libraries
(`aiohttp`, `httpx`), or move blocking work to a thread with `await asyncio.to_thread(func, arg)`.

### `TaskGroup` (Python 3.11+) — the modern way

```python
async def main():
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(download("a", 1))
        t2 = tg.create_task(download("b", 2))
    # here ALL tasks are finished
    print(t1.result(), t2.result())
```

If one task fails, the TaskGroup **cancels the others** and raises an `ExceptionGroup` — safer than `gather`.

**Limiting concurrency** with a `Semaphore` (e.g. max 3 downloads at once, to be polite to a server):

```python
sem = asyncio.Semaphore(3)
async def polite_download(name):
    async with sem:
        return await download(name, 1)
```

---

## 8. Choosing the right tool

```
Is the slow part WAITING (network / disk / database)?
├── YES (I/O-bound)
│   ├── a few to hundreds of tasks, normal libraries (requests...)  -> ThreadPoolExecutor
│   └── thousands of connections, async libraries available       -> asyncio
└── NO, it is CALCULATING (CPU-bound)
    ├── can you use NumPy/pandas (vectorized C code)?             -> do that first!
    └── pure Python heavy work                                    -> ProcessPoolExecutor
```

| Tool | Good for | Parallel CPU? | Overhead |
|---|---|---|---|
| `threading` / `ThreadPoolExecutor` | I/O-bound | ❌ (GIL) | small |
| `asyncio` | lots of I/O, network servers | ❌ (one thread) | very small per task |
| `multiprocessing` / `ProcessPoolExecutor` | CPU-bound | ✅ | big (new processes, copying data) |

> **Golden rule:** first make it **correct**, then **measure**, and only then make it fast. Concurrency adds complexity and bugs.

---

## 9. Measuring performance

### `time.perf_counter()` — a stopwatch

```python
import time
start = time.perf_counter()
total = sum(range(10_000_000))
elapsed = time.perf_counter() - start
print(f"took {elapsed:.3f} s")      # took 0.154 s  (your number will differ)
```

Use `perf_counter` (high precision), **not** `time.time()`, for measuring durations.

A reusable **timer decorator** (Day 22!):

```python
import functools

def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.3f}s")
        return result
    return wrapper
```

### `timeit` — compare small pieces of code fairly

It runs the code many times and avoids common measuring mistakes.

```python
import timeit
timeit.timeit("[x * 2 for x in range(1000)]", number=10_000)      # e.g. 0.38
timeit.timeit("list(map(lambda x: x * 2, range(1000)))", number=10_000)   # e.g. 0.62
```

From the terminal: `python -m timeit "sum(range(1000))"`

### `cProfile` — where does the time go?

A **profiler** tells you which functions take the most time. Optimize **those**, not what you guess.

```python
import cProfile, pstats
cProfile.run("main()", sort="cumulative")
```

From the terminal: `python -m cProfile -s cumulative my_script.py`

Columns: `ncalls` (how many calls), `tottime` (time inside the function itself), `cumtime` (including everything it calls).

## 10. Simple optimizations (before reaching for concurrency)

| Slow | Faster | Why |
|---|---|---|
| `if x in big_list` | `if x in big_set` | set lookup is O(1), list is O(n) |
| `s += piece` in a loop | `"".join(pieces)` | strings are immutable, `+=` copies each time |
| manual loop to build a list | list comprehension | less Python overhead |
| your own sum/max loop | built-ins `sum`, `max`, `min`, `sorted` | written in C |
| same expensive call repeated | `@functools.lru_cache` | remembers results (Day 23) |
| loops over numbers | NumPy vectorized (Day 28) | C speed |
| reading a huge file into a list | generator, line by line | less memory (Day 23) |
| global lookups in a hot loop | local variables | local lookup is faster |

---

## ⚠️ Common mistakes

**1. Using threads for CPU-bound work**
```python
# ❌ no faster (often slower) because of the GIL
with ThreadPoolExecutor() as pool: pool.map(count_primes, big_numbers)
# ✅
with ProcessPoolExecutor() as pool: pool.map(count_primes, big_numbers)
```

**2. Forgetting the main guard with processes (Windows)**
```python
# ❌ RuntimeError / endless process spawning on Windows
with ProcessPoolExecutor() as pool: ...
# ✅
if __name__ == "__main__":
    with ProcessPoolExecutor() as pool: ...
```

**3. `time.sleep` (or other blocking calls) inside `async def`** → freezes all tasks. Use `await asyncio.sleep`.

**4. Forgetting `await`**
```python
# ❌ creates a coroutine and never runs it ("RuntimeWarning: coroutine ... was never awaited")
async def main():
    download("a", 1)
# ✅
async def main():
    await download("a", 1)
```

**5. Calling `asyncio.run()` inside async code** → there can be only one running loop. Use `await` instead.

**6. Sharing data between threads without a lock** → race conditions. Use `Lock`, `queue.Queue`, or return values.

**7. Forgetting `join()`** → the program may continue (or exit) before threads finish.

**8. Lambdas / nested functions with ProcessPoolExecutor** → `PicklingError`. Define worker functions at module top level.

**9. Optimizing without measuring** → measure with `perf_counter` / `cProfile` first.

---

## 📋 Cheat sheet

```python
# threads
import threading
t = threading.Thread(target=f, args=(x,)); t.start(); t.join()
lock = threading.Lock();  with lock: shared += 1

# pools (same API for threads & processes)
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor, as_completed
with ThreadPoolExecutor(max_workers=10) as pool:
    results = list(pool.map(f, items))                 # ordered results
    futures = [pool.submit(f, x) for x in items]
    for fut in as_completed(futures): fut.result()     # fastest first
if __name__ == "__main__":
    with ProcessPoolExecutor() as pool: pool.map(cpu_func, items)

# asyncio
import asyncio
async def job(x): await asyncio.sleep(1); return x
async def main():
    results = await asyncio.gather(job(1), job(2))
    async with asyncio.TaskGroup() as tg: t = tg.create_task(job(3))
    await asyncio.wait_for(job(4), timeout=2)
    await asyncio.to_thread(blocking_func, arg)
asyncio.run(main())

# measuring
import time, timeit, cProfile
start = time.perf_counter(); ...; time.perf_counter() - start
timeit.timeit("code", number=1000)
cProfile.run("main()", sort="cumulative")     # python -m cProfile -s cumulative x.py

# I/O-bound -> threads / asyncio      CPU-bound -> processes (or NumPy)
```

---

## 💼 Interview questions

**Q1. What is the GIL and what does it mean for threads?**
The Global Interpreter Lock lets only one thread execute Python bytecode at a time in CPython. Threads still
help for I/O-bound work (the GIL is released while waiting), but not for CPU-bound Python code — use processes
for that. Python 3.13+ has an optional free-threaded build without the GIL.

**Q2. Concurrency vs parallelism?**
Concurrency is managing several tasks that make progress by taking turns (possibly on one core).
Parallelism is executing several tasks at the same instant on multiple cores.

**Q3. Threads vs processes vs asyncio — when do you use each?**
Threads: I/O-bound work with normal blocking libraries. asyncio: very many concurrent I/O operations with
async libraries, in one thread. Processes: CPU-bound work that needs multiple cores.

**Q4. What is a race condition? How do you prevent it?**
A bug where the result depends on the timing of threads accessing shared data (e.g. lost updates to a counter).
Prevent it with locks, thread-safe queues, immutable data, or by not sharing state at all.

**Q5. Why do you need `if __name__ == "__main__":` with multiprocessing on Windows?**
Windows starts child processes with "spawn", which imports the main module again. Without the guard, the
child would execute the top-level code and try to start processes again.

**Q6. What does `await` do?**
It suspends the current coroutine until the awaited operation finishes, giving control back to the event loop
so other tasks can run meanwhile.

**Q7. What happens if you call `time.sleep()` inside a coroutine?**
It blocks the whole event loop, so no other task can run during that time. Use `await asyncio.sleep()`.

**Q8. How do you find what makes a program slow?**
Measure: `time.perf_counter` for overall timing, `timeit` for small snippets, `cProfile` to see which functions
use the most time. Then optimize the hot spots (better algorithms/data structures first, concurrency later).

---

## ✅ Checklist before moving on

- [ ] I can explain concurrency vs parallelism and CPU-bound vs I/O-bound
- [ ] I can explain what the GIL is and why threads don't speed up CPU-bound code
- [ ] I can start and join threads, and fix a race condition with a `Lock`
- [ ] I can use `ThreadPoolExecutor` with `map` and with `submit` + `as_completed`
- [ ] I can use `ProcessPoolExecutor` and always put it under `if __name__ == "__main__":`
- [ ] I can write `async def` functions, use `await`, `asyncio.run`, `gather` and `TaskGroup`
- [ ] I know why `time.sleep` must not be used inside async code
- [ ] I can choose the right tool for a problem
- [ ] I can measure code with `perf_counter`, `timeit` and `cProfile`
- [ ] I know at least 5 simple optimizations

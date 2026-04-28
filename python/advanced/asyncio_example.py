# ─────────────────────────────────────────────
#  ASYNCIO  (*important)
# ─────────────────────────────────────────────
# asyncio = single-threaded concurrency using
# an event loop + coroutines.
# Best for I/O-bound tasks (network, disk).

import asyncio
import time

# ── Coroutine basics ─────────────────────────
async def say_hello():
    print("Hello!")

# Running a single coroutine
asyncio.run(say_hello())

# ── await — suspend and resume ────────────────
async def fetch_data(name, delay):
    print(f"  {name}: starting")
    await asyncio.sleep(delay)   # non-blocking sleep
    print(f"  {name}: done")
    return f"{name} result"

async def main_sequential():
    # Sequential — total time = sum of delays
    start = time.perf_counter()
    r1 = await fetch_data("Task A", 1)
    r2 = await fetch_data("Task B", 1)
    elapsed = time.perf_counter() - start
    print(f"Sequential: {elapsed:.2f}s → {r1}, {r2}")

asyncio.run(main_sequential())

# ── asyncio.gather — run concurrently ─────────
async def main_concurrent():
    # Concurrent — total time ≈ max of delays
    start = time.perf_counter()
    r1, r2, r3 = await asyncio.gather(
        fetch_data("Task A", 1),
        fetch_data("Task B", 0.5),
        fetch_data("Task C", 0.8),
    )
    elapsed = time.perf_counter() - start
    print(f"Concurrent: {elapsed:.2f}s → {r1}, {r2}, {r3}")

asyncio.run(main_concurrent())

# ── Tasks — fire and don't necessarily await ──
async def background_task(n):
    await asyncio.sleep(0.1 * n)
    print(f"  Background task {n} complete")
    return n * 10

async def main_tasks():
    # Create tasks — they start immediately
    task1 = asyncio.create_task(background_task(1))
    task2 = asyncio.create_task(background_task(2))
    task3 = asyncio.create_task(background_task(3))

    # Do other work while tasks run
    print("Doing other work...")
    await asyncio.sleep(0.05)
    print("Still doing work...")

    # Collect results when needed
    results = await asyncio.gather(task1, task2, task3)
    print(f"Results: {results}")

asyncio.run(main_tasks())

# ── asyncio.wait_for — timeout ────────────────
async def slow_operation():
    await asyncio.sleep(5)
    return "finished"

async def main_timeout():
    try:
        result = await asyncio.wait_for(slow_operation(), timeout=1.0)
    except asyncio.TimeoutError:
        print("Operation timed out!")

asyncio.run(main_timeout())

# ── Async context manager ─────────────────────
class AsyncDBConnection:
    async def __aenter__(self):
        print("Connecting to DB...")
        await asyncio.sleep(0.01)
        print("Connected")
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print("Disconnecting from DB")
        await asyncio.sleep(0.01)
        return False

    async def query(self, sql):
        await asyncio.sleep(0.01)
        return [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]

async def main_async_cm():
    async with AsyncDBConnection() as db:
        rows = await db.query("SELECT * FROM users")
        for row in rows:
            print(row)

asyncio.run(main_async_cm())

# ── Async iterator ────────────────────────────
class AsyncRange:
    def __init__(self, stop):
        self.stop = stop
        self.current = 0

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.current >= self.stop:
            raise StopAsyncIteration
        await asyncio.sleep(0.01)
        value = self.current
        self.current += 1
        return value

async def main_async_iter():
    async for num in AsyncRange(5):
        print(num, end=" ")
    print()

asyncio.run(main_async_iter())

# ── Async generator ───────────────────────────
async def async_fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        await asyncio.sleep(0)   # yield control
        yield a
        a, b = b, a + b

async def main_async_gen():
    fibs = [f async for f in async_fibonacci(10)]
    print(fibs)

asyncio.run(main_async_gen())

# ── Semaphore — limit concurrency ─────────────
async def limited_task(sem, task_id):
    async with sem:
        print(f"  Running task {task_id}")
        await asyncio.sleep(0.2)
        print(f"  Done task {task_id}")
        return task_id

async def main_semaphore():
    sem = asyncio.Semaphore(3)   # max 3 concurrent
    tasks = [limited_task(sem, i) for i in range(8)]
    results = await asyncio.gather(*tasks)
    print(f"Completed: {results}")

asyncio.run(main_semaphore())

# ── Queue — producer / consumer pattern ───────
async def producer(queue, n):
    for i in range(n):
        await asyncio.sleep(0.05)
        await queue.put(i)
        print(f"  Produced: {i}")
    await queue.put(None)   # sentinel

async def consumer(queue):
    while True:
        item = await queue.get()
        if item is None:
            break
        print(f"  Consumed: {item}")
        queue.task_done()

async def main_queue():
    queue = asyncio.Queue(maxsize=3)
    await asyncio.gather(producer(queue, 5), consumer(queue))

asyncio.run(main_queue())

# ── Event — synchronise coroutines ────────────
async def waiter(event, name):
    print(f"  {name} waiting for event...")
    await event.wait()
    print(f"  {name} got the event!")

async def setter(event):
    await asyncio.sleep(0.2)
    print("  Setting event!")
    event.set()

async def main_event():
    event = asyncio.Event()
    await asyncio.gather(
        waiter(event, "W1"),
        waiter(event, "W2"),
        setter(event),
    )

asyncio.run(main_event())

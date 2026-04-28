# ─────────────────────────────────────────────
#  MULTIPROCESSING
# ─────────────────────────────────────────────
# Each process has its own memory space and
# Python interpreter → bypasses the GIL.
# Best for CPU-bound tasks (heavy computation).

import multiprocessing as mp
import time
import os
from concurrent.futures import ProcessPoolExecutor, as_completed

# ── Why multiprocessing? ──────────────────────
# Threading can't run CPU-bound tasks in parallel
# because of the GIL. Multiprocessing spawns
# separate OS processes — true parallelism.

# ── Basic Process ─────────────────────────────
def worker(name, delay):
    print(f"  [{name}] PID={os.getpid()} starting")
    time.sleep(delay)
    print(f"  [{name}] done")

if __name__ == "__main__":
    p1 = mp.Process(target=worker, args=("A", 0.5))
    p2 = mp.Process(target=worker, args=("B", 0.3))

    p1.start()
    p2.start()

    p1.join()
    p2.join()
    print("Both processes done")

# ── CPU-bound comparison: serial vs parallel ──
def cpu_task(n):
    """Heavy computation — intentionally CPU-intensive."""
    return sum(i * i for i in range(n))

def run_serial(tasks):
    return [cpu_task(t) for t in tasks]

def run_parallel(tasks):
    with ProcessPoolExecutor() as executor:
        return list(executor.map(cpu_task, tasks))

if __name__ == "__main__":
    tasks = [5_000_000] * 4

    start = time.perf_counter()
    run_serial(tasks)
    print(f"Serial:   {time.perf_counter() - start:.2f}s")

    start = time.perf_counter()
    run_parallel(tasks)
    print(f"Parallel: {time.perf_counter() - start:.2f}s")

# ── Sharing data — Queue ──────────────────────
def producer(q, n):
    for i in range(n):
        q.put(i)
        print(f"  Produced: {i}")
    q.put(None)   # sentinel

def consumer(q):
    while True:
        item = q.get()
        if item is None:
            break
        print(f"  Consumed: {item}")

if __name__ == "__main__":
    q = mp.Queue()
    p = mp.Process(target=producer, args=(q, 5))
    c = mp.Process(target=consumer, args=(q,))
    p.start(); c.start()
    p.join();  c.join()

# ── Sharing data — Pipe ───────────────────────
def sender(conn):
    for msg in ["hello", "world", None]:
        conn.send(msg)
    conn.close()

def receiver(conn):
    while True:
        msg = conn.recv()
        if msg is None:
            break
        print(f"  Received: {msg}")

if __name__ == "__main__":
    parent_conn, child_conn = mp.Pipe()
    s = mp.Process(target=sender, args=(child_conn,))
    r = mp.Process(target=receiver, args=(parent_conn,))
    s.start(); r.start()
    s.join();  r.join()

# ── Shared memory — Value & Array ────────────
def increment(counter, lock, n):
    for _ in range(n):
        with lock:
            counter.value += 1

if __name__ == "__main__":
    counter = mp.Value("i", 0)       # shared integer
    lock = mp.Lock()

    processes = [mp.Process(target=increment, args=(counter, lock, 10000))
                 for _ in range(4)]
    for p in processes:
        p.start()
    for p in processes:
        p.join()

    print(f"Shared counter (expected 40000): {counter.value}")

# ── Shared Array ─────────────────────────────
def fill_array(arr, start, value):
    for i in range(start, start + 5):
        arr[i] = value

if __name__ == "__main__":
    shared_arr = mp.Array("i", 10)   # shared int array of size 10
    p1 = mp.Process(target=fill_array, args=(shared_arr, 0, 1))
    p2 = mp.Process(target=fill_array, args=(shared_arr, 5, 2))
    p1.start(); p2.start()
    p1.join();  p2.join()
    print(list(shared_arr))

# ── Pool — distribute work ────────────────────
def square(x):
    return x ** 2

if __name__ == "__main__":
    with mp.Pool(processes=4) as pool:
        results = pool.map(square, range(10))
    print(results)

    # starmap — multiple args
    pairs = [(1, 2), (3, 4), (5, 6)]
    with mp.Pool() as pool:
        sums = pool.starmap(lambda a, b: a + b, pairs)
    print(sums)

    # apply_async — non-blocking
    with mp.Pool(4) as pool:
        async_results = [pool.apply_async(square, (i,)) for i in range(8)]
        values = [r.get() for r in async_results]
    print(values)

# ── ProcessPoolExecutor (high-level) ─────────
def process_item(item):
    time.sleep(0.01)
    return item ** 2

if __name__ == "__main__":
    items = list(range(10))

    with ProcessPoolExecutor(max_workers=4) as executor:
        # map — ordered results
        results = list(executor.map(process_item, items))
        print(results)

    with ProcessPoolExecutor(max_workers=4) as executor:
        # as_completed — results as they finish
        futures = {executor.submit(process_item, i): i for i in items}
        for future in as_completed(futures):
            print(f"  {futures[future]}^2 = {future.result()}")

# ── Manager — shared high-level objects ───────
def worker_dict(d, key, value):
    d[key] = value

if __name__ == "__main__":
    with mp.Manager() as manager:
        shared_dict = manager.dict()
        shared_list = manager.list()

        processes = [
            mp.Process(target=worker_dict, args=(shared_dict, f"key{i}", i * 10))
            for i in range(5)
        ]
        for p in processes:
            p.start()
        for p in processes:
            p.join()

        print(dict(shared_dict))

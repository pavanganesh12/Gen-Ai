# ─────────────────────────────────────────────
#  MULTITHREADING
# ─────────────────────────────────────────────
# Threads share memory within one process.
# Good for I/O-bound tasks.
# Limited for CPU-bound tasks due to the GIL
# (Global Interpreter Lock).

import threading
import time
import queue
from concurrent.futures import ThreadPoolExecutor, as_completed

# ── Basic Thread ──────────────────────────────
def worker(name, delay):
    print(f"  [{name}] starting")
    time.sleep(delay)
    print(f"  [{name}] done")

t1 = threading.Thread(target=worker, args=("A", 0.5))
t2 = threading.Thread(target=worker, args=("B", 0.3))

t1.start()
t2.start()

t1.join()   # wait for t1 to finish
t2.join()   # wait for t2 to finish
print("Both threads finished")

# ── Daemon thread (dies when main thread exits) ──
def background():
    while True:
        print("  [daemon] heartbeat")
        time.sleep(0.5)

daemon = threading.Thread(target=background, daemon=True)
daemon.start()
time.sleep(1.2)   # daemon prints ~2 times then dies
print("Main thread done")

# ── Thread with return value via list ────────
results = []

def compute(x, out):
    out.append(x ** 2)

out = []
threads = [threading.Thread(target=compute, args=(i, out)) for i in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(sorted(out))

# ── Thread class subclassing ──────────────────
class DownloadThread(threading.Thread):
    def __init__(self, url, result_store):
        super().__init__()
        self.url = url
        self.result_store = result_store

    def run(self):
        # Simulate download
        time.sleep(0.1)
        self.result_store[self.url] = f"Content of {self.url}"

store = {}
threads = [DownloadThread(f"page{i}.html", store) for i in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()

for url, content in store.items():
    print(f"  {url}: {content[:30]}")

# ── Thread safety — Race condition ───────────
counter = 0

def unsafe_increment(n):
    global counter
    for _ in range(n):
        counter += 1   # NOT thread-safe!

threads = [threading.Thread(target=unsafe_increment, args=(10000,)) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"Unsafe counter (expected 50000): {counter}")   # likely < 50000

# ── Lock — prevent race conditions ───────────
safe_counter = 0
lock = threading.Lock()

def safe_increment(n):
    global safe_counter
    for _ in range(n):
        with lock:
            safe_counter += 1

threads = [threading.Thread(target=safe_increment, args=(10000,)) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"Safe counter (expected 50000):   {safe_counter}")   # always 50000

# ── RLock (reentrant lock) ────────────────────
rlock = threading.RLock()

def recursive_task(depth):
    with rlock:
        if depth > 0:
            recursive_task(depth - 1)   # can re-acquire same lock

recursive_task(5)
print("RLock recursion OK")

# ── Semaphore — limit concurrent access ───────
sem = threading.Semaphore(3)   # max 3 threads at once

def limited_worker(n):
    with sem:
        print(f"  Worker {n} running")
        time.sleep(0.1)
        print(f"  Worker {n} done")

threads = [threading.Thread(target=limited_worker, args=(i,)) for i in range(8)]
for t in threads:
    t.start()
for t in threads:
    t.join()

# ── Event — thread signalling ─────────────────
event = threading.Event()

def waiter_thread(name):
    print(f"  {name} waiting...")
    event.wait()   # blocks until event is set
    print(f"  {name} unblocked!")

def setter_thread():
    time.sleep(0.3)
    print("  Setting event!")
    event.set()

w1 = threading.Thread(target=waiter_thread, args=("W1",))
w2 = threading.Thread(target=waiter_thread, args=("W2",))
s  = threading.Thread(target=setter_thread)

w1.start(); w2.start(); s.start()
w1.join();  w2.join();  s.join()

# ── Queue — thread-safe communication ─────────
task_queue = queue.Queue()

def producer():
    for i in range(5):
        time.sleep(0.05)
        task_queue.put(i)
        print(f"  Produced: {i}")
    task_queue.put(None)   # sentinel

def consumer():
    while True:
        item = task_queue.get()
        if item is None:
            break
        print(f"  Consumed: {item}")
        task_queue.task_done()

p = threading.Thread(target=producer)
c = threading.Thread(target=consumer)
p.start(); c.start()
p.join();  c.join()

# ── ThreadPoolExecutor (high-level API) ───────
def fetch_page(url):
    time.sleep(0.1)   # simulate I/O
    return f"Response from {url}"

urls = [f"https://example.com/page{i}" for i in range(6)]

with ThreadPoolExecutor(max_workers=3) as executor:
    futures = {executor.submit(fetch_page, url): url for url in urls}
    for future in as_completed(futures):
        url = futures[future]
        result = future.result()
        print(f"  {url}: {result}")

# map() version — preserves order
with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(fetch_page, urls))
print(results)

# ── Thread-local storage ──────────────────────
local_data = threading.local()

def process_request(user_id):
    local_data.user = user_id   # each thread has its own .user
    time.sleep(0.01)
    print(f"  Thread processing user: {local_data.user}")

threads = [threading.Thread(target=process_request, args=(f"user{i}",)) for i in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()

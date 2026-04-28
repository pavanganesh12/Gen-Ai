# ─────────────────────────────────────────────
#  GENERATORS
# ─────────────────────────────────────────────
# Generators produce values lazily — one at a time.
# They use 'yield' instead of 'return' and
# remember their state between calls.

import sys

# ── Basic generator function ──────────────────
def count_up(start, stop):
    current = start
    while current <= stop:
        yield current
        current += 1

gen = count_up(1, 5)
print(next(gen))   # 1
print(next(gen))   # 2

for value in count_up(1, 5):
    print(value, end=" ")
print()

# ── Generator vs list — memory comparison ────
def large_range_list(n):
    return [i for i in range(n)]

def large_range_gen(n):
    for i in range(n):
        yield i

n = 1_000_000
lst = large_range_list(n)
gen = large_range_gen(n)

print(f"List size:      {sys.getsizeof(lst):>10,} bytes")
print(f"Generator size: {sys.getsizeof(gen):>10,} bytes")

# ── Generator expressions ─────────────────────
# Like list comprehensions but with ()
squares_gen = (x**2 for x in range(1, 6))
print(list(squares_gen))

# Can be used directly in functions
total = sum(x**2 for x in range(1, 101))
print(total)

# ── Infinite generator ────────────────────────
def naturals():
    n = 1
    while True:
        yield n
        n += 1

def take(n, iterable):
    for _, v in zip(range(n), iterable):
        yield v

print(list(take(10, naturals())))

# ── Fibonacci generator ───────────────────────
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fibs = fibonacci()
first_10 = [next(fibs) for _ in range(10)]
print(first_10)

# ── Pipelining generators ─────────────────────
def integers():
    n = 0
    while True:
        yield n
        n += 1

def even(iterable):
    for x in iterable:
        if x % 2 == 0:
            yield x

def squared(iterable):
    for x in iterable:
        yield x ** 2

# Pipeline: integers → even → squared
pipeline = squared(even(integers()))
print([next(pipeline) for _ in range(5)])   # [0, 4, 16, 36, 64]

# ── yield from ────────────────────────────────
def flatten(nested):
    for item in nested:
        if isinstance(item, list):
            yield from flatten(item)   # delegate to sub-generator
        else:
            yield item

nested_list = [1, [2, 3], [4, [5, 6]], 7]
print(list(flatten(nested_list)))   # [1, 2, 3, 4, 5, 6, 7]

# ── Sending values into a generator ──────────
def accumulator():
    total = 0
    while True:
        value = yield total    # yield sends total OUT, receives value IN
        if value is None:
            break
        total += value

acc = accumulator()
next(acc)              # prime the generator (advance to first yield)
print(acc.send(10))    # 10
print(acc.send(20))    # 30
print(acc.send(5))     # 35

# ── Generator state / throw / close ──────────
def controlled():
    try:
        for i in range(10):
            yield i
    except GeneratorExit:
        print("Generator was closed")
    except ValueError as e:
        print(f"Got error: {e}")

g = controlled()
print(next(g))     # 0
print(next(g))     # 1
g.throw(ValueError, "stop now")
g.close()

# ── Practical: chunked file reader ────────────
def read_in_chunks(filename, chunk_size=1024):
    """Read a large file in chunks without loading it all into memory."""
    with open(filename, "r") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            yield chunk

# ── Practical: data pipeline ─────────────────
import csv
import io

csv_data = "name,score\nAlice,90\nBob,85\nCarol,92\nDave,78\n"

def parse_csv(text):
    reader = csv.DictReader(io.StringIO(text))
    yield from reader

def filter_passing(records, threshold=80):
    for r in records:
        if int(r["score"]) >= threshold:
            yield r

def format_record(records):
    for r in records:
        yield f"{r['name']}: {r['score']}"

pipeline = format_record(filter_passing(parse_csv(csv_data)))
for line in pipeline:
    print(line)

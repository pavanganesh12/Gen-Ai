# ─────────────────────────────────────────────
#  CONTEXT MANAGERS
# ─────────────────────────────────────────────
# Context managers handle setup and teardown
# automatically via the 'with' statement.
# They implement __enter__ and __exit__.

import time
import sqlite3
import tempfile
from pathlib import Path
from contextlib import contextmanager, suppress, redirect_stdout
import io

# ── How 'with' works under the hood ──────────
f = open("test_cm.txt", "w")
f.__enter__()
f.write("hello\n")
f.__exit__(None, None, None)   # closes file

# Equivalent to:
with open("test_cm.txt", "w") as f:
    f.write("hello\n")
# file is automatically closed here

# ── Class-based context manager ───────────────
class Timer:
    """Measure execution time of a block."""

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.4f}s")
        return False   # False = don't suppress exceptions

with Timer() as t:
    time.sleep(0.05)
    total = sum(range(100_000))

print(f"Total: {total}, Time: {t.elapsed:.4f}s")

# ── Handling exceptions in __exit__ ──────────
class ManagedResource:
    def __enter__(self):
        print("Resource acquired")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Resource released")
        if exc_type is ValueError:
            print(f"Suppressing ValueError: {exc_val}")
            return True   # suppress the ValueError
        return False      # re-raise any other exception

with ManagedResource() as r:
    raise ValueError("handled gracefully")

print("Execution continues after suppressed exception")

# ── Generator-based context manager ──────────
@contextmanager
def timer_cm(label=""):
    start = time.perf_counter()
    try:
        yield                             # code inside 'with' runs here
    finally:
        elapsed = time.perf_counter() - start
        print(f"[{label}] {elapsed:.4f}s")

with timer_cm("loop"):
    x = sum(range(1_000_000))

# ── Managed temp file ─────────────────────────
@contextmanager
def temp_file(suffix=".txt"):
    path = Path(tempfile.mktemp(suffix=suffix))
    try:
        yield path
    finally:
        path.unlink(missing_ok=True)
        print(f"Cleaned up: {path.name}")

with temp_file() as p:
    p.write_text("Temporary data")
    print(p.read_text())

# ── Database transaction context manager ─────
@contextmanager
def db_transaction(conn):
    """Auto-commit on success, rollback on failure."""
    try:
        yield conn
        conn.commit()
        print("Transaction committed")
    except Exception as e:
        conn.rollback()
        print(f"Transaction rolled back: {e}")
        raise

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (id INTEGER, name TEXT)")

with db_transaction(conn):
    conn.execute("INSERT INTO users VALUES (1, 'Alice')")
    conn.execute("INSERT INTO users VALUES (2, 'Bob')")

rows = conn.execute("SELECT * FROM users").fetchall()
print(rows)

# ── contextlib utilities ──────────────────────

# suppress — silence specific exceptions
with suppress(FileNotFoundError):
    open("nonexistent_file.txt")
print("Continued after suppressed error")

# redirect_stdout — capture print output
buffer = io.StringIO()
with redirect_stdout(buffer):
    print("This goes to the buffer, not the console")

captured = buffer.getvalue()
print(f"Captured: {captured.strip()!r}")

# nullcontext — a no-op context manager (placeholder)
from contextlib import nullcontext

debug = False
ctx = timer_cm("debug") if debug else nullcontext()
with ctx:
    x = 1 + 1

# ── Nesting context managers ──────────────────
with open("file1.txt", "w") as f1, open("file2.txt", "w") as f2:
    f1.write("File 1")
    f2.write("File 2")

# ── Reusable / re-entrant context managers ───
from contextlib import ExitStack

files = ["file1.txt", "file2.txt"]

# ExitStack lets you manage a dynamic number of resources
with ExitStack() as stack:
    opened = [stack.enter_context(open(f, "r")) for f in files]
    for f in opened:
        print(f.name, ":", f.read())

# ── Cleanup ───────────────────────────────────
for fname in ["test_cm.txt", "file1.txt", "file2.txt"]:
    Path(fname).unlink(missing_ok=True)

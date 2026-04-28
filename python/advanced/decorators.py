# ─────────────────────────────────────────────
#  DECORATORS
# ─────────────────────────────────────────────
# A decorator is a function that wraps another
# function to extend its behaviour without
# modifying it directly.

import time
import functools

# ── How decorators work (manually) ───────────
def shout(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper

def greet(name):
    return f"hello, {name}"

shouting_greet = shout(greet)
print(shouting_greet("alice"))   # HELLO, ALICE

# ── Using @ syntax ────────────────────────────
@shout
def greet2(name):
    return f"hello, {name}"

print(greet2("bob"))   # HELLO, BOB

# ── Preserving metadata with functools.wraps ──
def my_decorator(func):
    @functools.wraps(func)    # preserves __name__, __doc__, etc.
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def say_hello():
    """Says hello."""
    print("Hello!")

say_hello()
print(say_hello.__name__)   # say_hello (not 'wrapper')
print(say_hello.__doc__)    # Says hello.

# ── Practical: Timer decorator ────────────────
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.1)
    return "done"

slow_function()

# ── Practical: Logger decorator ───────────────
def log(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] {func.__name__}(args={args}, kwargs={kwargs})")
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} returned {result!r}")
        return result
    return wrapper

@log
def add(a, b):
    return a + b

add(3, 4)

# ── Decorator with arguments ──────────────────
def repeat(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say(msg):
    print(msg)

say("Hello!")

# ── Retry decorator ───────────────────────────
def retry(max_attempts=3, delay=0.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
                    if attempt < max_attempts:
                        time.sleep(delay)
            raise RuntimeError(f"{func.__name__} failed after {max_attempts} attempts")
        return wrapper
    return decorator

call_count = 0

@retry(max_attempts=3)
def flaky_function():
    global call_count
    call_count += 1
    if call_count < 3:
        raise ValueError("Not ready yet")
    return "success"

print(flaky_function())

# ── Stacking decorators ───────────────────────
@timer
@log
def multiply(a, b):
    return a * b

multiply(5, 6)   # log runs first (innermost), then timer

# ── Class-based decorator ─────────────────────
class Memoize:
    """Cache results of expensive function calls."""
    def __init__(self, func):
        self.func = func
        self.cache = {}
        functools.update_wrapper(self, func)

    def __call__(self, *args):
        if args not in self.cache:
            self.cache[args] = self.func(*args)
        return self.cache[args]

@Memoize
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print([fibonacci(i) for i in range(10)])

# ── functools.cache (built-in memoization) ────
@functools.cache
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(50))

# ── Property decorator ────────────────────────
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("Radius must be non-negative")
        self._radius = value

    @property
    def area(self):
        import math
        return math.pi * self._radius ** 2

c = Circle(5)
print(c.area)
c.radius = 10
print(c.area)

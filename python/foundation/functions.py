# ─────────────────────────────────────────────
#  FUNCTIONS
# ─────────────────────────────────────────────

# ── Basic function ───────────────────────────
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))

# ── Default parameters ───────────────────────
def power(base, exp=2):
    return base ** exp

print(power(3))      # 9
print(power(3, 3))   # 27

# ── *args — variable positional arguments ────
def add(*nums):
    return sum(nums)

print(add(1, 2, 3, 4, 5))   # 15

# ── **kwargs — variable keyword arguments ────
def display(**info):
    for key, value in info.items():
        print(f"  {key}: {value}")

display(name="Alice", age=30, city="NY")

# ── Mixing all parameter types ────────────────
def mixed(a, b, *args, sep="-", **kwargs):
    print(f"a={a}, b={b}")
    print(f"args={args}")
    print(f"sep={sep}")
    print(f"kwargs={kwargs}")

mixed(1, 2, 3, 4, sep=":", x=10, y=20)

# ── Multiple return values ────────────────────
def min_max(numbers):
    return min(numbers), max(numbers)

lo, hi = min_max([3, 1, 4, 1, 5, 9])
print(f"min={lo}, max={hi}")

# ── Lambda (anonymous function) ───────────────
square = lambda x: x ** 2
print(square(5))

# Used inline
nums = [5, 2, 8, 1, 9]
nums.sort(key=lambda x: -x)   # sort descending
print(nums)

# ── Higher-order functions ────────────────────
def apply(func, value):
    return func(value)

print(apply(str.upper, "hello"))

# map / filter / reduce
from functools import reduce

doubled = list(map(lambda x: x * 2, [1, 2, 3]))
evens   = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4]))
total   = reduce(lambda x, y: x + y, [1, 2, 3, 4])

print(doubled, evens, total)

# ── Scope (LEGB) ─────────────────────────────
x = "global"

def outer():
    x = "enclosing"
    def inner():
        # x = "local"
        print(x)   # reads enclosing scope
    inner()

outer()

# global / nonlocal keywords
counter = 0

def increment():
    global counter
    counter += 1

increment()
increment()
print(counter)   # 2

# ── Recursive function ────────────────────────
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))   # 120

# ── Docstring ────────────────────────────────
def divide(a, b):
    """
    Divide a by b.

    Args:
        a (float): numerator
        b (float): denominator

    Returns:
        float: result of a / b

    Raises:
        ZeroDivisionError: if b is 0
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

print(divide(10, 4))
print(divide.__doc__)

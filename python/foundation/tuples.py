# ─────────────────────────────────────────────
#  TUPLES
# ─────────────────────────────────────────────
# Ordered, immutable, allows duplicates

# ── Creation ─────────────────────────────────
t1 = (1, 2, 3)
t2 = 1, 2, 3          # parentheses optional
single = (42,)         # trailing comma needed for single element
empty = ()
from_list = tuple([1, 2, 3])

print(t1, t2, single, empty)

# ── Indexing & slicing ────────────────────────
coords = (10, 20, 30)
print(coords[0])      # 10
print(coords[-1])     # 30
print(coords[0:2])    # (10, 20)
print(coords[::-1])   # (30, 20, 10)

# ── Immutability ─────────────────────────────
# coords[0] = 99   # TypeError — cannot modify

# But a tuple CAN contain mutable objects
mixed = ([1, 2], "hello", 3)
mixed[0].append(3)
print(mixed)    # ([1, 2, 3], 'hello', 3)

# ── Tuple operations ─────────────────────────
a = (1, 2, 3)
b = (4, 5, 6)
print(a + b)      # concatenation
print(a * 3)      # repetition
print(len(a))
print(3 in a)

# ── Unpacking ────────────────────────────────
x, y, z = (10, 20, 30)
print(x, y, z)

first, *rest = (1, 2, 3, 4, 5)
print(first, rest)

# Swap using tuple packing/unpacking
a, b = 1, 2
a, b = b, a
print(a, b)

# ── Named tuples ─────────────────────────────
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y)         # attribute access
print(p[0], p[1])       # index access
print(p)

Color = namedtuple("Color", "r g b")
red = Color(255, 0, 0)
print(red)
print(red._asdict())    # convert to dict

# ── When to use tuple vs list ─────────────────
# Use tuple for:
#   - Fixed data (coordinates, RGB, DB rows)
#   - Dictionary keys (lists can't be dict keys)
#   - Multiple return values from functions
#   - Slightly more memory efficient than lists

d = {(0, 0): "origin", (1, 0): "right"}
print(d[(0, 0)])

# ── count & index ─────────────────────────────
t = (1, 2, 2, 3, 2, 4)
print(t.count(2))    # 3
print(t.index(3))    # 3 (first position)

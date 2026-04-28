# ─────────────────────────────────────────────
#  SETS
# ─────────────────────────────────────────────
# Unordered, unique elements, mutable

# ── Creation ─────────────────────────────────
s = {1, 2, 3, 4, 5}
from_list = set([1, 1, 2, 2, 3])   # duplicates removed
empty = set()                        # NOT {} — that's a dict

print(from_list)    # {1, 2, 3}

# ── Adding & removing ─────────────────────────
s.add(6)
s.add(3)            # duplicate — ignored silently
s.remove(1)         # raises KeyError if missing
s.discard(99)       # safe — no error if missing
popped = s.pop()    # removes arbitrary element
print(s)

# ── Membership ───────────────────────────────
print(2 in s)       # O(1) lookup — much faster than list
print(99 not in s)

# ── Set operations ───────────────────────────
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print("Union:       ", A | B)           # all elements
print("Intersection:", A & B)           # common elements
print("Difference:  ", A - B)           # in A but not B
print("Sym. diff:   ", A ^ B)           # in one but not both

# Method equivalents
print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(A.symmetric_difference(B))

# ── Subset / Superset ─────────────────────────
small = {1, 2}
big   = {1, 2, 3, 4}

print(small.issubset(big))       # True
print(big.issuperset(small))     # True
print(small.isdisjoint({5, 6}))  # True — no common elements

# ── Frozen set (immutable) ────────────────────
fs = frozenset([1, 2, 3])
print(fs)
# fs.add(4)  # AttributeError — immutable

# ── Set comprehension ─────────────────────────
even_squares = {x**2 for x in range(10) if x % 2 == 0}
print(even_squares)

# ── Practical: remove duplicates while preserving order ──
data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
unique_ordered = list(dict.fromkeys(data))   # dict preserves insertion order
print(unique_ordered)

# Or just use set (order not guaranteed)
unique = list(set(data))
print(unique)

# ── Practical: find common items ─────────────
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
common = set(list1) & set(list2)
print(common)   # {3, 4, 5}

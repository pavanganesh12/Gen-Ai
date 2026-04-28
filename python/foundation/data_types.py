# ─────────────────────────────────────────────
#  DATA TYPES
# ─────────────────────────────────────────────

# ── Numeric ──────────────────────────────────
i = 42           # int
f = 3.14         # float
c = 2 + 3j       # complex

print(type(i), type(f), type(c))
print(int(f))            # float → int
print(float(i))          # int → float

# Large integers — no overflow in Python
big = 10 ** 100
print(big)

# ── String ───────────────────────────────────
s1 = "Hello"
s2 = 'World'
s3 = """Multi
line"""

print(s1 + " " + s2)     # concatenation
print(s1 * 3)             # repetition
print(len(s1))            # length
print(s1[0], s1[-1])      # indexing
print(s1[1:4])            # slicing
print(s1.upper(), s1.lower())
print("  spaces  ".strip())
print("a,b,c".split(","))
print("-".join(["a", "b", "c"]))
print(f"Name: {s1}, Len: {len(s1)}")   # f-string

# ── Boolean ──────────────────────────────────
t, f_val = True, False
print(t and f_val, t or f_val, not t)
print(bool(0), bool(""), bool([]))     # falsy values
print(bool(1), bool("hi"), bool([1]))  # truthy values

# ── None ─────────────────────────────────────
nothing = None
print(nothing is None)   # True

# ── Type conversions ─────────────────────────
print(int("123"))
print(float("3.14"))
print(str(100))
print(list("abc"))       # ['a', 'b', 'c']
print(tuple([1, 2, 3]))
print(set([1, 1, 2, 3])) # removes duplicates

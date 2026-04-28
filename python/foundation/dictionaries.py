# ─────────────────────────────────────────────
#  DICTIONARIES
# ─────────────────────────────────────────────

# ── Creation ─────────────────────────────────
person = {"name": "Alice", "age": 30, "city": "NY"}
empty  = {}
from_keys = dict.fromkeys(["a", "b", "c"], 0)
from_pairs = dict([("x", 1), ("y", 2)])

print(person)
print(from_keys)

# ── Accessing ────────────────────────────────
print(person["name"])               # direct access
print(person.get("age"))            # safe access
print(person.get("phone", "N/A"))   # default if missing

# ── Modifying ────────────────────────────────
person["email"] = "alice@example.com"   # add
person["age"] = 31                      # update
del person["city"]                      # delete
popped = person.pop("email", None)      # remove & return

print(person)

# ── Checking membership ───────────────────────
print("name" in person)        # checks keys
print("Alice" in person.values())

# ── Iterating ────────────────────────────────
for key in person:
    print(key)

for key, value in person.items():
    print(f"  {key}: {value}")

for value in person.values():
    print(value)

# ── Merging ──────────────────────────────────
defaults = {"theme": "dark", "lang": "en"}
user_prefs = {"lang": "fr", "font": "mono"}

# Python 3.9+ merge operator
merged = defaults | user_prefs
print(merged)

# update() method (in-place)
defaults.update(user_prefs)
print(defaults)

# ── Dictionary comprehension ──────────────────
squares = {x: x**2 for x in range(1, 6)}
print(squares)

filtered = {k: v for k, v in squares.items() if v > 5}
print(filtered)

# ── Nested dictionary ─────────────────────────
users = {
    "alice": {"age": 30, "role": "admin"},
    "bob":   {"age": 25, "role": "user"},
}

print(users["alice"]["role"])

for username, info in users.items():
    print(f"{username}: age={info['age']}, role={info['role']}")

# ── defaultdict ───────────────────────────────
from collections import defaultdict

word_count = defaultdict(int)
for word in "the cat sat on the mat the cat".split():
    word_count[word] += 1

print(dict(word_count))

# ── Counter ───────────────────────────────────
from collections import Counter

counts = Counter("mississippi")
print(counts)
print(counts.most_common(3))

# ── OrderedDict ───────────────────────────────
from collections import OrderedDict

od = OrderedDict()
od["first"] = 1
od["second"] = 2
od["third"] = 3
print(list(od.keys()))

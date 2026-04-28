# ─────────────────────────────────────────────
#  CONDITIONS
# ─────────────────────────────────────────────

# ── if / elif / else ─────────────────────────
score = 75

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Score {score} → Grade {grade}")

# ── Ternary (one-liner if-else) ───────────────
age = 20
status = "adult" if age >= 18 else "minor"
print(status)

# ── Nested if ────────────────────────────────
num = 15
if num > 0:
    if num % 2 == 0:
        print(f"{num} is positive and even")
    else:
        print(f"{num} is positive and odd")
else:
    print(f"{num} is non-positive")

# ── Truthy / Falsy conditions ─────────────────
items = []
if not items:
    print("List is empty")

name = "Alice"
if name:
    print(f"Hello, {name}")

# ── Chained comparisons ───────────────────────
x = 5
if 0 < x < 10:
    print(f"{x} is between 0 and 10")

# ── match-case (Python 3.10+) ─────────────────
command = "quit"

match command:
    case "start":
        print("Starting...")
    case "stop" | "quit":
        print("Stopping...")
    case _:
        print(f"Unknown command: {command}")

# ── match with conditions (guard) ─────────────
point = (3, 0)

match point:
    case (x, 0):
        print(f"On x-axis at x={x}")
    case (0, y):
        print(f"On y-axis at y={y}")
    case (x, y):
        print(f"Point at ({x}, {y})")

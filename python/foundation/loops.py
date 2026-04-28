# ─────────────────────────────────────────────
#  LOOPS
# ─────────────────────────────────────────────

# ── for loop ─────────────────────────────────
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# range()
for i in range(5):           # 0 to 4
    print(i, end=" ")
print()

for i in range(1, 10, 2):    # 1,3,5,7,9
    print(i, end=" ")
print()

# ── while loop ───────────────────────────────
count = 0
while count < 5:
    print(count, end=" ")
    count += 1
print()

# ── break ────────────────────────────────────
for i in range(10):
    if i == 5:
        break
    print(i, end=" ")
print("— broke at 5")

# ── continue ─────────────────────────────────
for i in range(10):
    if i % 2 == 0:
        continue
    print(i, end=" ")    # prints odd numbers only
print()

# ── for-else (runs if loop completed without break) ──
for i in range(5):
    if i == 10:
        break
else:
    print("Loop completed normally")

# ── enumerate ────────────────────────────────
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# ── zip ──────────────────────────────────────
names = ["Alice", "Bob", "Carol"]
scores = [90, 85, 92]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# ── Nested loops ─────────────────────────────
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i*j}", end="  ")
    print()

# ── List comprehension (concise loop) ────────
squares = [x**2 for x in range(1, 6)]
print(squares)

evens = [x for x in range(20) if x % 2 == 0]
print(evens)

# ─────────────────────────────────────────────
#  OPERATORS
# ─────────────────────────────────────────────

# ── Arithmetic ───────────────────────────────
print(10 + 3)   # 13  addition
print(10 - 3)   # 7   subtraction
print(10 * 3)   # 30  multiplication
print(10 / 3)   # 3.33 true division
print(10 // 3)  # 3   floor division
print(10 % 3)   # 1   modulus
print(10 ** 3)  # 1000 exponentiation

# ── Comparison ───────────────────────────────
a, b = 5, 10
print(a == b)   # False
print(a != b)   # True
print(a < b)    # True
print(a > b)    # False
print(a <= 5)   # True
print(b >= 10)  # True

# ── Assignment ───────────────────────────────
x = 10
x += 5;  print(x)   # 15
x -= 3;  print(x)   # 12
x *= 2;  print(x)   # 24
x //= 5; print(x)   # 4
x **= 3; print(x)   # 64
x %= 10; print(x)   # 4

# ── Logical ──────────────────────────────────
print(True and False)   # False
print(True or False)    # True
print(not True)         # False

# Short-circuit evaluation
print(0 or "default")   # "default"
print(5 and "yes")      # "yes"

# ── Identity ─────────────────────────────────
lst1 = [1, 2]
lst2 = [1, 2]
lst3 = lst1

print(lst1 == lst2)    # True  (equal value)
print(lst1 is lst2)    # False (different objects)
print(lst1 is lst3)    # True  (same object)

# ── Membership ───────────────────────────────
nums = [1, 2, 3, 4]
print(3 in nums)        # True
print(5 not in nums)    # True
print("lo" in "hello")  # True

# ── Bitwise ──────────────────────────────────
print(5 & 3)    # 1   AND
print(5 | 3)    # 7   OR
print(5 ^ 3)    # 6   XOR
print(~5)       # -6  NOT
print(5 << 1)   # 10  left shift
print(5 >> 1)   # 2   right shift

# ── Operator precedence (PEMDAS) ─────────────
print(2 + 3 * 4)     # 14  (not 20)
print((2 + 3) * 4)   # 20

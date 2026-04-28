# ─────────────────────────────────────────────
#  VARIABLES
# ─────────────────────────────────────────────

# Basic assignment
name = "Alice"
age = 30
height = 5.7
is_active = True

print(name, age, height, is_active)

# Multiple assignment
x = y = z = 0
a, b, c = 1, 2, 3
print(x, y, z)
print(a, b, c)

# Swapping values
a, b = b, a
print(f"After swap: a={a}, b={b}")

# Dynamic typing — variable type can change
value = 10
print(type(value))   # <class 'int'>
value = "ten"
print(type(value))   # <class 'str'>

# Constants (Python convention: ALL_CAPS)
MAX_SIZE = 100
PI = 3.14159

# Checking type and identity
print(isinstance(age, int))       # True
print(id(name))                   # memory address

# Deleting a variable
temp = "temporary"
del temp
# print(temp)  # Would raise NameError

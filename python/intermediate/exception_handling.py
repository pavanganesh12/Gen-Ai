# ─────────────────────────────────────────────
#  EXCEPTION HANDLING
# ─────────────────────────────────────────────

# ── Basic try / except ────────────────────────
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Caught: {e}")

# ── Multiple except blocks ────────────────────
def parse_input(value):
    try:
        number = int(value)
        result = 100 / number
        return result
    except ValueError:
        print(f"'{value}' is not a valid integer")
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except (TypeError, AttributeError) as e:
        print(f"Type error: {e}")

parse_input("abc")
parse_input("0")
parse_input("5")

# ── else clause (runs if no exception) ────────
try:
    x = int("42")
except ValueError:
    print("Bad input")
else:
    print(f"Parsed successfully: {x}")

# ── finally clause (always runs) ──────────────
def read_file(filename):
    f = None
    try:
        f = open(filename, "r")
        return f.read()
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        return None
    finally:
        if f:
            f.close()
            print("File closed")

read_file("nonexistent.txt")

# ── Raising exceptions ────────────────────────
def set_age(age):
    if not isinstance(age, int):
        raise TypeError(f"Age must be int, got {type(age).__name__}")
    if age < 0 or age > 150:
        raise ValueError(f"Age {age} is out of valid range (0-150)")
    return age

try:
    set_age(-5)
except ValueError as e:
    print(f"ValueError: {e}")

try:
    set_age("old")
except TypeError as e:
    print(f"TypeError: {e}")

# ── Re-raising exceptions ─────────────────────
def process():
    try:
        raise ValueError("something went wrong")
    except ValueError as e:
        print(f"Logging error: {e}")
        raise   # re-raise the same exception

try:
    process()
except ValueError as e:
    print(f"Handled at top level: {e}")

# ── Exception chaining ────────────────────────
try:
    try:
        int("bad")
    except ValueError as original:
        raise RuntimeError("Processing failed") from original
except RuntimeError as e:
    print(f"RuntimeError: {e}")
    print(f"Caused by: {e.__cause__}")

# ── Custom exceptions ─────────────────────────
class AppError(Exception):
    """Base class for application errors."""
    pass

class ValidationError(AppError):
    def __init__(self, field, message):
        self.field = field
        self.message = message
        super().__init__(f"[{field}] {message}")

class NotFoundError(AppError):
    def __init__(self, resource, id_):
        super().__init__(f"{resource} with id={id_} not found")
        self.resource = resource
        self.id = id_

def get_user(user_id):
    users = {1: "Alice", 2: "Bob"}
    if user_id not in users:
        raise NotFoundError("User", user_id)
    return users[user_id]

def create_user(name):
    if not name or not isinstance(name, str):
        raise ValidationError("name", "must be a non-empty string")
    return name.strip()

for uid in [1, 99]:
    try:
        print(get_user(uid))
    except NotFoundError as e:
        print(f"Not found: {e}")

try:
    create_user("")
except ValidationError as e:
    print(f"Validation failed on '{e.field}': {e.message}")

# ── Context manager for suppressing exceptions ─
from contextlib import suppress

with suppress(FileNotFoundError):
    open("missing_file.txt")
print("Execution continued after suppressed error")

# ── Exception hierarchy ───────────────────────
# BaseException
#  └─ Exception
#      ├─ ArithmeticError
#      │   ├─ ZeroDivisionError
#      │   └─ OverflowError
#      ├─ LookupError
#      │   ├─ IndexError
#      │   └─ KeyError
#      ├─ TypeError
#      ├─ ValueError
#      ├─ IOError / OSError
#      │   └─ FileNotFoundError
#      └─ RuntimeError

# Catching broad exceptions (use sparingly)
try:
    data = {}
    print(data["key"])
except Exception as e:
    print(f"Unexpected error ({type(e).__name__}): {e}")

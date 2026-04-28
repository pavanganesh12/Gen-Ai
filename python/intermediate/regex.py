# ─────────────────────────────────────────────
#  REGULAR EXPRESSIONS (regex)
# ─────────────────────────────────────────────

import re

# ── Pattern cheat sheet ───────────────────────
# .       any character except newline
# \d      digit [0-9]
# \D      non-digit
# \w      word char [a-zA-Z0-9_]
# \W      non-word char
# \s      whitespace
# \S      non-whitespace
# ^       start of string
# $       end of string
# *       0 or more
# +       1 or more
# ?       0 or 1 (optional)
# {n}     exactly n
# {n,m}   n to m
# [abc]   character class
# [^abc]  negated class
# (...)   group
# |       OR
# \b      word boundary

# ── re.match vs re.search vs re.fullmatch ────
text = "Hello, World! Hello again."

# match — only at the START of string
m = re.match(r"Hello", text)
print(m.group() if m else "No match")

# search — anywhere in string
s = re.search(r"World", text)
print(s.group() if s else "No match")

# fullmatch — entire string must match
f = re.fullmatch(r"\d+", "12345")
print(f.group() if f else "No match")

# ── re.findall ────────────────────────────────
words = re.findall(r"Hello", text)
print(words)   # ['Hello', 'Hello']

# All words
all_words = re.findall(r"\b\w+\b", text)
print(all_words)

# ── re.finditer (iterator of match objects) ───
for match in re.finditer(r"Hello", text):
    print(f"Found '{match.group()}' at {match.start()}-{match.end()}")

# ── Groups ────────────────────────────────────
date_str = "Today is 2025-06-15 and tomorrow is 2025-06-16"
pattern = r"(\d{4})-(\d{2})-(\d{2})"

for match in re.finditer(pattern, date_str):
    year, month, day = match.groups()
    print(f"Date: {year}/{month}/{day}")

# Named groups
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", date_str)
if m:
    print(m.group("year"), m.group("month"), m.group("day"))
    print(m.groupdict())

# ── re.sub — substitution ─────────────────────
# Replace all digits with #
masked = re.sub(r"\d", "#", "Phone: 123-456-7890")
print(masked)

# Replace with function
def double_num(match):
    return str(int(match.group()) * 2)

result = re.sub(r"\d+", double_num, "I have 3 cats and 12 dogs")
print(result)   # I have 6 cats and 24 dogs

# Count replacements
cleaned, count = re.subn(r"\s+", " ", "too   many    spaces")
print(cleaned, f"({count} replacements)")

# ── re.split ──────────────────────────────────
parts = re.split(r"[,;\s]+", "one, two;   three    four")
print(parts)

# ── Compiled patterns (reuse for performance) ─
email_pattern = re.compile(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
)

emails = [
    "alice@example.com",
    "not-an-email",
    "bob.smith@company.org",
    "invalid@",
]
for e in emails:
    if email_pattern.fullmatch(e):
        print(f"  Valid:   {e}")
    else:
        print(f"  Invalid: {e}")

# ── Flags ─────────────────────────────────────
# re.IGNORECASE / re.I
m = re.search(r"hello", "Hello World", re.IGNORECASE)
print(m.group())

# re.MULTILINE / re.M  — ^ and $ match each line
text_ml = "line1\nline2\nline3"
lines = re.findall(r"^\w+", text_ml, re.MULTILINE)
print(lines)

# re.DOTALL / re.S — . matches newline too
m = re.search(r"start.*end", "start\nmiddle\nend", re.DOTALL)
print(m.group() if m else "No match")

# ── Lookahead & Lookbehind ────────────────────
# Positive lookahead (?=...)
prices = re.findall(r"\d+(?= dollars)", "I have 50 dollars and 30 euros")
print(prices)    # ['50']

# Negative lookahead (?!...)
non_dollars = re.findall(r"\d+(?! dollars)", "I have 50 dollars and 30 euros")
print(non_dollars)

# Positive lookbehind (?<=...)
amounts = re.findall(r"(?<=\$)\d+", "Price: $99 and $150")
print(amounts)   # ['99', '150']

# ── Practical examples ────────────────────────
# Validate phone number
def is_valid_phone(phone):
    return bool(re.fullmatch(r"\+?1?\s?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}", phone))

phones = ["123-456-7890", "+1 (800) 555-1234", "bad-phone", "5551234"]
for p in phones:
    print(f"  {'valid' if is_valid_phone(p) else 'invalid'}: {p}")

# Extract URLs
html = '<a href="https://example.com">link1</a> <a href="http://test.org/path">link2</a>'
urls = re.findall(r'href="([^"]+)"', html)
print(urls)

# Password validator: min 8 chars, 1 upper, 1 lower, 1 digit
def validate_password(pw):
    checks = {
        "min 8 chars":  r".{8,}",
        "uppercase":    r"[A-Z]",
        "lowercase":    r"[a-z]",
        "digit":        r"\d",
    }
    for label, pattern in checks.items():
        if not re.search(pattern, pw):
            return False, f"Missing: {label}"
    return True, "OK"

for pwd in ["weak", "StrongPass1", "nouppercase1"]:
    ok, msg = validate_password(pwd)
    print(f"  '{pwd}': {'PASS' if ok else 'FAIL'} — {msg}")

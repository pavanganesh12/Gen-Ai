# ─────────────────────────────────────────────
#  FILE HANDLING
# ─────────────────────────────────────────────

import os
import shutil
from pathlib import Path

# ── Writing a file ────────────────────────────
with open("sample.txt", "w") as f:
    f.write("Line 1: Hello, World!\n")
    f.write("Line 2: Python file handling\n")
    f.write("Line 3: Reading and writing files\n")

# writelines() — no automatic newlines added
with open("sample2.txt", "w") as f:
    lines = ["apple\n", "banana\n", "cherry\n"]
    f.writelines(lines)

# ── Reading a file ────────────────────────────
# read() — entire file as string
with open("sample.txt", "r") as f:
    content = f.read()
    print(content)

# readline() — one line at a time
with open("sample.txt", "r") as f:
    first_line = f.readline()
    print(f"First: {first_line.strip()}")

# readlines() — list of all lines
with open("sample.txt", "r") as f:
    lines = f.readlines()
    print(lines)

# Iterate line by line (memory efficient)
with open("sample.txt", "r") as f:
    for line in f:
        print(line.strip())

# ── Append mode ───────────────────────────────
with open("sample.txt", "a") as f:
    f.write("Line 4: Appended line\n")

# ── File cursor / seek ────────────────────────
with open("sample.txt", "r") as f:
    f.seek(7)                  # move to byte position 7
    print(f.read(5))           # read 5 bytes
    print(f.tell())            # current position

# ── Binary files ──────────────────────────────
# Write binary
with open("data.bin", "wb") as f:
    f.write(bytes([0, 1, 2, 255, 128]))

# Read binary
with open("data.bin", "rb") as f:
    data = f.read()
    print(list(data))

# ── Checking existence ────────────────────────
print(os.path.exists("sample.txt"))
print(os.path.isfile("sample.txt"))
print(os.path.isdir("sample.txt"))

# ── pathlib (modern approach) ─────────────────
path = Path("sample.txt")
print(path.exists())
print(path.name)           # sample.txt
print(path.stem)           # sample
print(path.suffix)         # .txt
print(path.parent)         # current dir
print(path.stat().st_size) # file size in bytes

# Writing & reading with pathlib
p = Path("pathlib_demo.txt")
p.write_text("Hello from pathlib!\nLine 2\n")
print(p.read_text())

# ── File & directory operations ───────────────
# List files in current directory
for item in Path(".").iterdir():
    print(item.name, "DIR" if item.is_dir() else "FILE")

# Create directory
Path("test_dir").mkdir(exist_ok=True)

# Copy file
shutil.copy("sample.txt", "test_dir/sample_copy.txt")

# Move / rename
os.rename("sample2.txt", "fruits.txt")

# ── CSV file ──────────────────────────────────
import csv

# Write CSV
with open("users.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age", "city"])
    writer.writerows([
        ["Alice", 30, "New York"],
        ["Bob",   25, "London"],
        ["Carol", 35, "Tokyo"],
    ])

# Read CSV
with open("users.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(dict(row))

# ── Temp files ────────────────────────────────
import tempfile

with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as tmp:
    tmp.write("Temporary content")
    tmp_path = tmp.name

print(f"Temp file: {tmp_path}")
print(Path(tmp_path).read_text())
os.unlink(tmp_path)   # clean up

# ── Cleanup demo files ────────────────────────
for fname in ["sample.txt", "fruits.txt", "data.bin", "pathlib_demo.txt", "users.csv"]:
    Path(fname).unlink(missing_ok=True)

shutil.rmtree("test_dir", ignore_errors=True)

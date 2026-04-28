# ─────────────────────────────────────────────
#  LISTS
# ─────────────────────────────────────────────

# ── Creation ─────────────────────────────────
nums = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True, None]
empty = []
from_range = list(range(1, 6))

# ── Indexing & slicing ────────────────────────
print(nums[0])      # 1   (first)
print(nums[-1])     # 5   (last)
print(nums[1:4])    # [2, 3, 4]
print(nums[::-1])   # [5, 4, 3, 2, 1] reversed
print(nums[::2])    # [1, 3, 5] every other

# ── Modifying ────────────────────────────────
nums.append(6)          # add to end
nums.insert(0, 0)       # insert at index
nums.extend([7, 8])     # add multiple items
print(nums)

nums.remove(0)          # remove by value (first match)
popped = nums.pop()     # remove & return last
popped2 = nums.pop(0)   # remove & return at index
print(nums)

# ── Searching ────────────────────────────────
letters = ["b", "a", "c", "a"]
print(letters.index("a"))    # 1 (first occurrence)
print(letters.count("a"))    # 2
print("c" in letters)        # True

# ── Sorting ──────────────────────────────────
letters.sort()               # in-place ascending
print(letters)
letters.sort(reverse=True)   # in-place descending
print(letters)

words = ["banana", "apple", "cherry"]
sorted_words = sorted(words, key=len)   # by length, returns new list
print(sorted_words)

# ── List operations ───────────────────────────
a = [1, 2, 3]
b = [4, 5, 6]
print(a + b)        # concatenation
print(a * 3)        # repetition
print(len(a))
print(sum(a))
print(min(a), max(a))

# ── Copying ──────────────────────────────────
original = [1, [2, 3], 4]
shallow = original.copy()       # or original[:]
import copy
deep = copy.deepcopy(original)  # fully independent

shallow[1].append(99)
print("original:", original)    # inner list affected
print("deep:    ", deep)        # fully independent

# ── List comprehensions ───────────────────────
squares       = [x**2 for x in range(1, 6)]
even_squares  = [x**2 for x in range(1, 11) if x % 2 == 0]
matrix_flat   = [cell for row in [[1,2],[3,4]] for cell in row]

print(squares)
print(even_squares)
print(matrix_flat)

# ── Unpacking ────────────────────────────────
first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)

# ── 2D list (matrix) ─────────────────────────
matrix = [[1, 2, 3],
          [4, 5, 6],
          [7, 8, 9]]

for row in matrix:
    print(row)

print(matrix[1][2])   # 6

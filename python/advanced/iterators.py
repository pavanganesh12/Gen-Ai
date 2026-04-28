# ─────────────────────────────────────────────
#  ITERATORS
# ─────────────────────────────────────────────
# An ITERABLE has __iter__() → returns an iterator
# An ITERATOR has __next__() → returns next value
#                and __iter__() → returns self

# ── How for loops work under the hood ────────
nums = [1, 2, 3]

# This is what Python does internally:
iterator = iter(nums)           # calls nums.__iter__()
print(next(iterator))           # 1  — calls iterator.__next__()
print(next(iterator))           # 2
print(next(iterator))           # 3
# next(iterator)                # StopIteration

# ── Checking iterability ──────────────────────
from collections.abc import Iterable, Iterator

print(isinstance([1, 2], Iterable))       # True
print(isinstance("hello", Iterable))      # True
print(isinstance(42, Iterable))           # False

it = iter([1, 2, 3])
print(isinstance(it, Iterator))           # True
print(isinstance([1, 2, 3], Iterator))    # False — list is iterable, not iterator

# ── Custom Iterator class ─────────────────────
class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self      # the object itself is the iterator

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

for n in CountDown(5):
    print(n, end=" ")
print()

# ── Separating iterable from iterator ────────
class NumberRange:
    """Iterable — can be iterated multiple times."""
    def __init__(self, start, stop):
        self.start = start
        self.stop = stop

    def __iter__(self):
        return NumberRangeIterator(self.start, self.stop)  # fresh iterator each time

class NumberRangeIterator:
    """Iterator — stateful, single-pass."""
    def __init__(self, current, stop):
        self.current = current
        self.stop = stop

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.stop:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

r = NumberRange(1, 6)
print(list(r))   # [1, 2, 3, 4, 5]
print(list(r))   # [1, 2, 3, 4, 5] — can iterate again

# ── Infinite Iterator ─────────────────────────
class Fibonacci:
    def __init__(self):
        self.a, self.b = 0, 1

    def __iter__(self):
        return self

    def __next__(self):
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        return value

import itertools
fibs = Fibonacci()
first_10 = list(itertools.islice(fibs, 10))
print(first_10)

# ── itertools — powerful iterator tools ───────
import itertools

# count — infinite counter
counter = itertools.count(start=10, step=2)
print(list(itertools.islice(counter, 5)))   # [10, 12, 14, 16, 18]

# cycle — infinite cycle
cycler = itertools.cycle(["A", "B", "C"])
print(list(itertools.islice(cycler, 7)))    # ['A', 'B', 'C', 'A', 'B', 'C', 'A']

# repeat
print(list(itertools.repeat(0, 5)))         # [0, 0, 0, 0, 0]

# chain — flatten iterables
chained = itertools.chain([1, 2], [3, 4], [5])
print(list(chained))                        # [1, 2, 3, 4, 5]

# chain.from_iterable
nested = [[1, 2], [3, 4], [5]]
print(list(itertools.chain.from_iterable(nested)))

# zip_longest
a = [1, 2, 3]
b = ["a", "b"]
print(list(itertools.zip_longest(a, b, fillvalue="-")))

# compress — filter by selector
data     = ["a", "b", "c", "d", "e"]
selector = [1, 0, 1, 0, 1]
print(list(itertools.compress(data, selector)))   # ['a', 'c', 'e']

# dropwhile / takewhile
nums = [1, 3, 5, 2, 4, 6]
print(list(itertools.dropwhile(lambda x: x % 2, nums)))   # [2, 4, 6]
print(list(itertools.takewhile(lambda x: x % 2, nums)))   # [1, 3, 5]

# groupby
data = [("a", 1), ("a", 2), ("b", 3), ("b", 4), ("c", 5)]
for key, group in itertools.groupby(data, key=lambda x: x[0]):
    print(key, list(group))

# product — cartesian product
print(list(itertools.product("AB", [1, 2])))

# permutations
print(list(itertools.permutations("ABC", 2)))

# combinations
print(list(itertools.combinations("ABCD", 2)))

# combinations_with_replacement
print(list(itertools.combinations_with_replacement("AB", 2)))

# accumulate
print(list(itertools.accumulate([1, 2, 3, 4, 5])))            # running sum
import operator
print(list(itertools.accumulate([1, 2, 3, 4, 5], operator.mul)))  # running product

# ============================================================================
# TUTORIAL.py
# Every Python tool used in files 01 to 29, and nothing else.
# Read it top to bottom, or run it:  python TUTORIAL.py
# Every example checks itself with `assert`. If a claim in a comment were
# wrong, the file would crash on that line.
#
# PRIORITY LABELS (assuming the test gives you one function to fill in)
#   [MUST] MUST KNOW              you will use this in almost every question
#   [ONCE] READ ONCE              understand it, no need to memorise
#   [SKIP] SKIP IF SHORT ON TIME  only a few questions need it
#
# CONTENTS
#   [MUST] 1.  Variables and swapping
#   [MUST] 2.  if / elif / else
#   [MUST] 3.  Lists
#   [MUST] 4.  Slicing
#   [MUST] 5.  Strings
#   [MUST] 6.  Dictionaries
#   [MUST] 7.  Sets
#   [MUST] 8.  Stack (a list used in a special way)
#   [MUST] 9.  for loops
#   [MUST] 10. while loops
#   [MUST] 11. for or while? How to choose
#   [MUST] 12. Two pointers
#   [MUST] 13. Running best (max / min so far)
#   [ONCE] 14. Functions
#   [ONCE] 15. Classes: Node and Solution
#   [MUST] 16. Linked lists
#   [MUST] 17. Grids (lists inside lists)
#   [SKIP] 18. Bit operations
#   [SKIP] 19. heapq
#   [MUST] 20. Which tool for which problem
#   [MUST] 21. Things to remember (cheat sheet)
#   [ONCE] 22. Tips for the test
# ============================================================================


# ============================================================================
# 1. VARIABLES AND SWAPPING   [MUST KNOW]
# ============================================================================
# A variable is a name for a value. No type is written.

count = 0
count += 1              # same as: count = count + 1
assert count == 1

# Swap two values in one line. No temporary variable is needed.
# Used in: 01 reverse-string, 07 move-zeroes.
a = 1
b = 2
a, b = b, a
assert (a, b) == (2, 1)

# The same trick sets several variables at once.
rows, cols = 3, 4
assert rows == 3 and cols == 4


# ============================================================================
# 2. IF / ELIF / ELSE   [MUST KNOW]
# ============================================================================
# Comparisons:  ==  !=  <  >  <=  >=
# Join them with:  and  or  not

x = 5
if x > 10:
    size = "big"
elif x > 3:
    size = "medium"
else:
    size = "small"
assert size == "medium"

# Python lets you chain comparisons. Used in 24 number-of-islands to check
# that a cell is inside the grid.
r = 2
assert 0 <= r < 5                 # same as: 0 <= r and r < 5

# "Empty" things count as False: 0, "", [], {}, None.
# So `if not stack:` means "if the stack is empty".
# And `while n:` means "while n is not 0" (03 count-1).
stack = []
assert not stack


# ============================================================================
# 3. LISTS   [MUST KNOW]
# ============================================================================
# An ordered collection. Indexes start at 0.

nums = [10, 20, 30, 40]

assert nums[0] == 10              # first
assert nums[-1] == 40             # last (negative counts from the end)
assert len(nums) == 4             # how many items
assert len(nums) - 1 == 3         # index of the last item

nums.append(50)                   # add to the end
assert nums == [10, 20, 30, 40, 50]

last = nums.pop()                 # remove AND return the last item
assert last == 50
assert nums == [10, 20, 30, 40]

nums.extend([50, 60])             # add many items at once (18 flatten)
assert nums == [10, 20, 30, 40, 50, 60]

nums[0] = 99                      # change an item in place
assert nums[0] == 99

# A list of n copies of the same value. Used in 21 product-of-array.
result = [1] * 4
assert result == [1, 1, 1, 1]

# Is a value in the list? This is SLOW, O(n): Python checks every item.
# For fast lookups use a dictionary or a set (sections 6 and 7).
assert 20 in nums

# Sorting. .sort() changes the list itself and returns None.
# So NEVER write:  nums = nums.sort()
words = [3, 1, 2]
words.sort()
assert words == [1, 2, 3]

# Sort by a rule with key=. `lambda x: x[0]` is a tiny function that
# means "given x, use x[0]". Here: sort intervals by their start.
# Used in: 02 sort-by-start-time, 19 merge-intervals.
intervals = [[8, 10], [1, 3], [2, 6]]
intervals.sort(key=lambda x: x[0])
assert intervals == [[1, 3], [2, 6], [8, 10]]


# ============================================================================
# 4. SLICING   [MUST KNOW]
# ============================================================================
# list[start:end] copies a part. `start` is included, `end` is NOT.

letters = ["a", "b", "c", "d", "e"]

assert letters[1:3] == ["b", "c"]        # index 1 and 2
assert letters[:2] == ["a", "b"]         # from the beginning
assert letters[3:] == ["d", "e"]         # to the end
assert letters[::-1] == ["e", "d", "c", "b", "a"]   # reversed copy

# Slicing works on strings too. Used in 27 min-substring: s[left:right + 1]
# The + 1 is there because the end index is not included.
text = "ADOBEC"
assert text[1:4] == "DOB"

# Tip: [::-1] is the quickest way to reverse. If the question says
# "in place" or "no extra memory", use two pointers instead (section 12).


# ============================================================================
# 5. STRINGS   [MUST KNOW]
# ============================================================================
# A string CANNOT be changed after it is made. s[0] = "x" is an error.
# To edit one: turn it into a list, edit the list, join it back.

s = "hello"
chars = list(s)                   # ['h', 'e', 'l', 'l', 'o']
chars[0] = "j"
s = "".join(chars)                # glue the list back into a string
assert s == "jello"

# Loop over the characters.
vowels = 0
for ch in "education":
    if ch in "aeiou":             # `in` also checks inside a string
        vowels += 1
assert vowels == 5

# Build a string piece by piece. Used in: 10 encode.
encoded = ""
for ch in "abc":
    encoded += ch.upper()
assert encoded == "ABC"

# Opening-bracket check from 11 valid-parenthesis.
assert "(" in "({["

# Asking about one character. Used in 29 valid-palindrome.
assert "a".isalnum() and "7".isalnum()      # a letter or a digit?
assert not ",".isalnum() and not " ".isalnum() and not "_".isalnum()
assert "A".lower() == "a"                    # lowercase copy
assert "Madam".lower() == "madam"            # works on whole strings too


# ============================================================================
# 6. DICTIONARIES   [MUST KNOW]
# ============================================================================
# Stores key -> value pairs. Finding a key is FAST, O(1), however big the
# dictionary is. That speed is the reason to use one.
# Other names for it: hash map, map.

ages = {"ali": 30, "sara": 25}

assert ages["ali"] == 30          # read
ages["omar"] = 40                 # add or overwrite
assert "omar" in ages             # is the KEY there? (fast)
assert len(ages) == 3

# ages["nobody"] would crash with KeyError.
# .get(key, default) returns the default when the key is missing.
assert ages.get("nobody", 0) == 0

# --- Pattern A: counting --------------------------------------------------
# Used in: 04 min-freq, 05 valid-anagram, 27 min-substring.
# Read the line as: "the old count (or 0 if there is none), plus 1".
freq = {}
for ch in "aabbbc":
    freq[ch] = freq.get(ch, 0) + 1
assert freq == {"a": 2, "b": 3, "c": 1}

# --- Pattern B: remember what you have seen ------------------------------
# Used in: 06 2sum. Store value -> index, then ask "did I already see the
# partner I need?" in O(1).
seen = {}
nums = [3, 4, 5]
target = 7
pair = None
for i in range(len(nums)):
    diff = target - nums[i]
    if diff in seen:
        pair = [seen[diff], i]
    seen[nums[i]] = i
assert pair == [0, 1]

# --- Pattern C: lookup table ---------------------------------------------
# Used in: 10 encode. Replaces a long chain of if / elif.
next_vowel = {"a": "e", "e": "i", "i": "o", "o": "u", "u": "a"}
assert next_vowel["u"] == "a"

# --- Useful extras --------------------------------------------------------
assert min(freq.values()) == 1            # smallest VALUE
assert min(freq, key=freq.get) == "c"     # the KEY that has the smallest value
assert max(freq, key=freq.get) == "b"     # the KEY that has the largest value

# Two dictionaries are equal when they hold the same keys and values.
# Another way to do the anagram check in 05: count both strings, compare.
assert {"a": 1, "b": 2} == {"b": 2, "a": 1}


# ============================================================================
# 7. SETS   [MUST KNOW]
# ============================================================================
# A set is a dictionary with keys only: no duplicates, fast `in`.
# Use it when you only need "have I seen this before?".
# Used in: 13 detect-cycle.

visited = set()                   # NOT {} ; {} makes an empty dictionary
visited.add(5)
visited.add(5)                    # adding again does nothing
assert 5 in visited
assert len(visited) == 1


# ============================================================================
# 8. STACK   [MUST KNOW]
# ============================================================================
# A stack is not a new type. It is a normal list where you only touch
# the END: append() to push, pop() to take the newest item back out.
# "Last in, first out", like a pile of plates.

stack = []
stack.append("a")                 # push
stack.append("b")
assert stack[-1] == "b"           # look at the top without removing it
assert stack.pop() == "b"         # newest comes out first
assert stack.pop() == "a"
assert not stack                  # empty

# stack.pop() on an empty list CRASHES. Always check `if not stack` first.
# 11 valid-parenthesis does exactly this.

# --- Use 1: matching pairs (11 valid-parenthesis) -------------------------
# Push every opener. On a closer, the top of the stack must be its partner.
def is_valid(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        else:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack              # leftovers mean an opener was never closed

assert is_valid("([{}])")
assert not is_valid("(]")
assert not is_valid("((")

# --- Use 2: "work still to do" list ---------------------------------------
# Used in: 18 flatten-nested-array, 24 number-of-islands.
# Put the starting item on the stack. Loop while the stack is not empty:
# pop one, handle it, push whatever new work it uncovers.
# This replaces recursion, so nothing can hit Python's recursion limit.
nested = [1, [2, [3, 4]], 5]
flat = []
stack = nested[::-1]              # reversed, so the first item pops first
while stack:
    item = stack.pop()
    if type(item) == list:
        stack.extend(item[::-1])
    else:
        flat.append(item)
assert flat == [1, 2, 3, 4, 5]


# ============================================================================
# 9. FOR LOOPS   [MUST KNOW]
# ============================================================================
# Use `for` when you know what you are walking over: a list, a string,
# or a fixed number of times.

# range(n) gives 0, 1, ..., n-1. The end number is NOT included.
assert list(range(4)) == [0, 1, 2, 3]
assert list(range(1, 4)) == [1, 2, 3]             # start at 1 (17 max-subarray)

# Counting DOWN: range(start, stop, step). Stop is still not included,
# so stop at -1 to reach index 0. Used in 21 product-of-array, 22 spiral.
assert list(range(3, -1, -1)) == [3, 2, 1, 0]

nums = [5, 6, 7]

# Style 1: by index. Use it when you need the position i.
total = 0
for i in range(len(nums)):
    total += nums[i]
assert total == 18

# Style 2: by value. Simpler when the position does not matter.
total = 0
for n in nums:
    total += n
assert total == 18

# Unpack pairs directly. Used in 19 merge-intervals and 24 islands.
starts = []
for start, end in [[1, 3], [2, 6]]:
    starts.append(start)
assert starts == [1, 2]

# `_` is a name for "I do not need this value". Used in 16 reverse-bits:
# for _ in range(32) means "do this 32 times".
times = 0
for _ in range(3):
    times += 1
assert times == 3

# break leaves the loop now. continue skips to the next round.
found = None
for n in [1, 3, 8, 5]:
    if n % 2 == 1:
        continue                  # skip odd numbers
    found = n
    break                         # stop at the first even number
assert found == 8

# for ... else: the else part runs ONLY if the loop never hit `break`.
# Used in 11 valid-parenthesis: "no bracket was wrong, so now check the
# stack is empty".
for n in [1, 3, 5]:
    if n == 4:
        break
else:
    found = "no 4 here"
assert found == "no 4 here"


# ============================================================================
# 10. WHILE LOOPS   [MUST KNOW]
# ============================================================================
# Use `while` when you do NOT know the number of rounds, only the
# condition for stopping.

# RULE: something inside the loop must move you toward the stop
# condition. If nothing changes, the loop never ends.

# Shape 1: two pointers closing in (section 12).
left = 0
right = 4
steps = 0
while left < right:
    left += 1
    right -= 1
    steps += 1
assert steps == 2

# Shape 2: until a number runs out. Used in 03 count-1 and 25 add.
n = 13                            # binary 1101
ones = 0
while n:                          # stops when n becomes 0
    n &= n - 1                    # removes the lowest 1 bit (section 18)
    ones += 1
assert ones == 3

# Shape 3: until a stack is empty.  while stack:   (section 8)
# Shape 4: until a linked list ends. while current: (section 16)
# Shape 5: two conditions. The loop runs while BOTH are true.
#          while fast and fast.next:                (section 16)


# ============================================================================
# 11. FOR OR WHILE? HOW TO CHOOSE   [MUST KNOW]
# ============================================================================
#   "Go through every item once"              -> for
#   "Do this exactly N times"                 -> for _ in range(N)
#   "Two indexes moving toward each other"    -> while left < right
#   "Until the stack / number / list is done" -> while
#   "Walk a linked list"                      -> while current
#   "I need two indexes moving at different speeds" -> while
#
# TIP: if you are confused, write it as a while loop. A while loop shows
# every step: where the index starts, the condition, and how it moves.
# Any for loop can be written as a while loop:

nums = [5, 6, 7]

total_for = 0
for i in range(len(nums)):
    total_for += nums[i]

total_while = 0
i = 0                             # 1. start
while i < len(nums):              # 2. condition
    total_while += nums[i]
    i += 1                        # 3. move. Forget this = infinite loop
assert total_for == total_while == 18

# 08 remove-duplicates has i and j moving at different speeds: j is the
# for loop, i moves only sometimes. If that mix is confusing, rewrite it as
# a while loop that moves both by hand.


# ============================================================================
# 12. TWO POINTERS   [MUST KNOW]
# ============================================================================
# Two index variables into the same list. Avoids a loop inside a loop,
# so O(n) instead of O(n^2).

# --- Shape A: from both ends, moving inward -------------------------------
# For: reversing, palindromes, pairs in a sorted list.
# Used in: 01 reverse-string, 20 most-water, 29 valid-palindrome.
chars = ["a", "b", "c", "d"]
left = 0
right = len(chars) - 1
while left < right:
    chars[left], chars[right] = chars[right], chars[left]
    left += 1
    right -= 1
assert chars == ["d", "c", "b", "a"]

# --- Shape B: slow and fast, same direction -------------------------------
# `fast` reads every item. `slow` marks where the next "kept" item goes.
# For: removing or moving items in place.
# Used in: 07 move-zeroes, 08 remove-duplicates.
arr = [0, 1, 0, 2]
slow = 0
for fast in range(len(arr)):
    if arr[fast] != 0:
        arr[slow], arr[fast] = arr[fast], arr[slow]
        slow += 1
assert arr == [1, 2, 0, 0]

# --- Shape C: sliding window ----------------------------------------------
# left and right mark the two edges of a window. Grow it on the right;
# shrink it on the left while it is still valid.
# For: "shortest / longest substring that ...". Used in: 27 min-substring.

# --- Shape D: from the middle, moving outward -----------------------------
# Used in: 23 palindromic-substrings. Start at a centre and step apart
# while both ends match.
word = "racecar"
left = right = 3                  # the middle 'e'
while left >= 0 and right < len(word) and word[left] == word[right]:
    left -= 1
    right += 1
assert right - left - 1 == 7      # the whole word is a palindrome


# ============================================================================
# 13. RUNNING BEST (MAX / MIN SO FAR)   [MUST KNOW]
# ============================================================================
# Keep one variable for "the best answer seen so far" and update it on
# every step. Used in: 09 max-profit, 17 max-subarray, 20 most-water,
# 27 min-substring, 28 max-path-sum.

assert max(3, 7) == 7
assert min(3, 7) == 3
assert max([4, 9, 2]) == 9        # also works on a whole list

# How to START the variable matters:
#   best = 0             only if the answer can never be below 0
#   best = nums[0]       safe when the list is not empty (17 max-subarray)
#   best = float("-inf") smaller than every number, for a maximum
#   best = float("inf")  larger than every number, for a minimum
assert float("-inf") < -1000000
assert float("inf") > 1000000

# Example: starting at 0 would be WRONG here, because every number is
# negative and the real answer is -1.
nums = [-5, -1, -3]
best = float("-inf")
for n in nums:
    best = max(best, n)
assert best == -1

# Running SUM with a restart is Kadane's algorithm (17 max-subarray):
# at each number, either extend the current run or start a new one.
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
curr = best = nums[0]
for i in range(1, len(nums)):
    curr = max(nums[i], curr + nums[i])
    best = max(best, curr)
assert best == 6


# ============================================================================
# 14. FUNCTIONS   [READ ONCE (but `return` is MUST KNOW)]
# ============================================================================
# def name(inputs):  ...  return output

def add_one(n):
    return n + 1

assert add_one(4) == 5

# A function with no `return` gives back None. 01 reverse-string returns
# nothing on purpose: it changes the list it was given.

# Type hints are optional labels. Python does not enforce them. LeetCode
# style code has them:  def f(self, nums: list[int]) -> int:
def total(nums: list[int]) -> int:
    return sum(nums)

assert total([1, 2, 3]) == 6

# IMPORTANT: a list passed to a function is the SAME list, not a copy.
# Changing it inside changes it outside.
def add_zero(items):
    items.append(0)

data = [1]
add_zero(data)
assert data == [1, 0]

# Early return: handle the odd cases first, then write the main logic.
# Used in 15 delete-middle and 27 min-substring.
def first_item(items):
    if not items:
        return None
    return items[0]

assert first_item([]) is None     # compare with None using `is`
assert first_item([7, 8]) == 7

# A function inside a function. The inner one can READ outer variables.
# To CHANGE one it must say `nonlocal`. Used in 23 palindromic-substrings.
def count_to(n):
    count = 0

    def bump():
        nonlocal count            # without this line, count += 1 crashes
        count += 1

    for _ in range(n):
        bump()
    return count

assert count_to(3) == 3

# Recursion: a function that calls itself. It needs a stop case.
# Used in 28 max-path-sum, where dfs(node) calls dfs on both children and
# stops at `if not node: return 0`.
def depth(nested):
    if type(nested) != list:      # stop case
        return 0
    deepest = 0
    for item in nested:
        deepest = max(deepest, depth(item))
    return deepest + 1

assert depth([1, [2, [3]]]) == 3


# ============================================================================
# 15. CLASSES: NODE AND SOLUTION   [READ ONCE (you read classes, you do not write them)]
# ============================================================================
# A class is a template for objects. You need only two kinds here.

# --- Kind 1: a data holder ------------------------------------------------
# __init__ runs when the object is created. `self` is the object itself;
# it is always the first parameter and you never pass it yourself.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None          # None means "nothing comes after me"

n = Node(10)                      # calls __init__(n, 10)
assert n.data == 10
assert n.next is None

# --- Kind 2: the Solution wrapper -----------------------------------------
# Test platforms give you this shell and call your method. Write your
# code inside the method. To try it yourself: Solution().method(...)
class Solution:
    def double(self, n: int) -> int:
        return n * 2

assert Solution().double(4) == 8

# self.something is a variable that belongs to the object and lasts
# between method calls. Used in 26 stream-median (self.small, self.large)
# and 28 max-path-sum (self.max_sum).
class Counter:
    def __init__(self):
        self.total = 0

    def add(self, n):
        self.total += n           # must write self.total, not total

c = Counter()
c.add(2)
c.add(3)
assert c.total == 5


# ============================================================================
# 16. LINKED LISTS   [MUST KNOW for linked list questions]
# ============================================================================
# A chain of Node objects. Each one points to the next; the last points
# to None. There are no indexes: you can only walk from the head.

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)         # 10 -> 20 -> 30 -> None

# --- Walk the list --------------------------------------------------------
values = []
current = head
while current:                    # stops when current is None
    values.append(current.data)
    current = current.next        # the "i += 1" of linked lists
assert values == [10, 20, 30]

# --- Slow and fast pointers -----------------------------------------------
# slow moves 1 step, fast moves 2. When fast reaches the end, slow is on
# the middle. Used in 14 and 15 delete-middle.
# The condition `fast and fast.next` is needed because fast.next.next
# crashes if fast.next is None.
slow = head
fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
assert slow.data == 20

# --- Delete a node --------------------------------------------------------
# You cannot remove a node directly. Make the node BEFORE it skip over it.
# So you need a `prev` pointer one step behind.
prev = head                       # the 10 node
prev.next = prev.next.next        # 10 now points to 30; 20 is gone
assert head.next.data == 30

# --- Reverse (12 reverse-linked-list) -------------------------------------
# Three steps per node, in this order. Save `next` FIRST, because the
# second line destroys that link.
prev = None
current = head
while current:
    next_node = current.next      # 1. save
    current.next = prev           # 2. point backwards
    prev = current                # 3. move both forward
    current = next_node
head = prev                       # prev ends on the new first node
assert head.data == 30 and head.next.data == 10

# TIP: draw the boxes and arrows on paper for linked lists. It is the
# fastest way to see which pointer must change first.


# ============================================================================
# 17. GRIDS (LISTS INSIDE LISTS)   [MUST KNOW for grid questions]
# ============================================================================
# grid[row][col]. Row first, then column.

grid = [
    [1, 2, 3],
    [4, 5, 6],
]
rows = len(grid)                  # number of rows
cols = len(grid[0])               # number of columns
assert (rows, cols) == (2, 3)
assert grid[1][2] == 6            # row 1, column 2

# Visit every cell.
total = 0
for r in range(rows):
    for c in range(cols):
        total += grid[r][c]
assert total == 21

# The four neighbours of a cell, as (row change, column change).
# Always check the new cell is inside the grid before reading it.
# Used in 24 number-of-islands.
directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
neighbours = []
r, c = 0, 0
for dr, dc in directions:
    nr = r + dr
    nc = c + dc
    if 0 <= nr < rows and 0 <= nc < cols:
        neighbours.append(grid[nr][nc])
assert neighbours == [4, 2]       # below and right; up and left are outside

# 22 spiral-matrix uses four boundary variables (top, bottom, left,
# right) and moves each one inward after walking that side.


# ============================================================================
# 18. BIT OPERATIONS   [SKIP IF SHORT ON TIME (learn only the three tricks)]
# ============================================================================
# Numbers are stored in binary. These operators work on single bits.
# Used in: 03 count-1, 16 reverse-bits, 25 add.
# Write binary in Python with 0b in front: 0b101 is 5.

assert 0b1100 & 0b1010 == 0b1000  # AND: 1 only where BOTH have 1
assert 0b1100 | 0b1010 == 0b1110  # OR:  1 where EITHER has 1
assert 0b1100 ^ 0b1010 == 0b0110  # XOR: 1 where they DIFFER
assert 0b0011 << 1 == 0b0110      # shift left  = multiply by 2
assert 0b0110 >> 1 == 0b0011      # shift right = divide by 2, drop remainder

# Three tricks to remember:
n = 0b1101
assert n & 1 == 1                 # the LAST bit (1 means the number is odd)
assert n >> 1 == 0b110            # drop the last bit
assert n & (n - 1) == 0b1100      # switch off the LOWEST 1 bit

# bin() shows the binary form, useful for debugging.
assert bin(5) == "0b101"

# Why 25 add works:  a ^ b  adds without carrying.
#                    (a & b) << 1  is the carries, moved one place left.
a, b = 5, 3
assert (a ^ b) + ((a & b) << 1) == 8


# ============================================================================
# 19. HEAPQ   [SKIP IF SHORT ON TIME]
# ============================================================================
# A heap is a list that always gives you its SMALLEST item fast.
# heapq is part of Python itself. Used in: 26 stream-median.

import heapq

heap = []
heapq.heappush(heap, 5)
heapq.heappush(heap, 1)
heapq.heappush(heap, 3)
assert heap[0] == 1               # look at the smallest, without removing
assert heapq.heappop(heap) == 1   # remove and return the smallest
assert heapq.heappop(heap) == 3

# Python has no "largest first" heap. The trick: store NEGATIVE numbers,
# then flip the sign again when you take one out.
max_heap = []
for n in [5, 1, 3]:
    heapq.heappush(max_heap, -n)
assert -heapq.heappop(max_heap) == 5


# ============================================================================
# 20. WHICH TOOL FOR WHICH PROBLEM   [MUST KNOW]
# ============================================================================
#   The question says ...                    Reach for ...
#   ---------------------------------------  --------------------------------
#   count how many times / frequency         dictionary with .get(key, 0) + 1
#   anagram / same letters                   two count dictionaries, compare
#   find a pair / "have I seen X"            dictionary or set
#   reverse / palindrome / in place          two pointers from both ends
#   remove or move items in place            slow and fast pointers
#   brackets / matching / undo / nested      stack
#   shortest or longest substring            sliding window
#   best sum / best profit / largest         running best (section 13)
#   overlapping ranges / meetings            sort first, then one pass
#   linked list middle or cycle              slow and fast pointers
#   linked list reverse or delete            prev / current / next pointers
#   grid, islands, connected regions         nested loops + stack flood fill
#   tree                                     recursion (a dfs function)
#   "kth largest" / median / always smallest heapq
#   "without + or -", bits, powers of two    bit operations
#   product or sum of "everything except i"  one pass left, one pass right


# ============================================================================
# 21. THINGS TO REMEMBER (CHEAT SHEET)   [MUST KNOW]
# ============================================================================
#   len(x)                   size of a list, string, dictionary or set
#   range(n)                 0 .. n-1
#   range(a, b)              a .. b-1
#   range(n - 1, -1, -1)     n-1 down to 0
#   x[-1]                    last item
#   x[::-1]                  reversed copy
#   x[a:b]                   items a .. b-1
#   lst.append(v)            add to the end
#   lst.pop()                remove and return the last item
#   lst.extend(other)        add every item of another list
#   lst.sort()               sort in place (returns None)
#   lst.sort(key=lambda x: x[0])   sort by the first element
#   [0] * n                  list of n zeros
#   list(s)                  string -> list of characters
#   "".join(lst)             list of characters -> string
#   ch.isalnum()             is it a letter or digit?
#   s.lower()                lowercase copy
#   d.get(k, 0)              value, or 0 if the key is missing
#   k in d                   is the key present? (fast)
#   d.values()               all the values
#   min(d, key=d.get)        key with the smallest value
#   set()  .add(v)  v in s   empty set, add, fast lookup
#   max(a, b)  min(a, b)     larger / smaller
#   float("inf")             bigger than any number
#   a, b = b, a              swap
#   x is None                the correct way to test for None
#   type(x) == list          is x a list? (18 flatten)
#   heapq.heappush(h, v)     add to a heap
#   heapq.heappop(h)         remove and return the smallest


# ============================================================================
# 22. TIPS FOR THE TEST   [READ ONCE]
# ============================================================================
#   1. Read the example input and output before reading your code idea.
#      Say out loud what the answer should be.
#   2. Start with the simplest version that works, even a slow one. A
#      slow correct answer beats a fast broken one. Then improve it.
#   3. Confused by a for loop? Rewrite it as a while loop with an index
#      you move yourself (section 11).
#   4. Trace your loop by hand on a 3-item example. Write down each
#      variable after each round. Most bugs show up in the first 2 rounds.
#   5. Check these inputs before you submit:
#        empty list or string        one item
#        all items the same          all negative numbers
#        already sorted              the answer at the very start or end
#   6. Off-by-one checks:
#        the last index is len(x) - 1
#        range and slices do NOT include the end
#        `while left < right` stops when they meet; `<=` handles the middle
#   7. Never call .pop() or read [0] on something that may be empty.
#   8. Never read .next of something that may be None.
#   9. Do not name variables str, list, map, dict, min, max, sum or type.
#      Those names are Python tools and you lose them (file 11 names one str).
#   10. Stuck on a crash? Add print(variable) inside the loop and look at
#       the values. Remove the prints before you submit.
#   11. Be ready to state time and space cost:
#        one loop over n items            O(n)
#        a loop inside a loop             O(n^2)
#        sorting                          O(n log n)
#        dictionary / set lookup          O(1)
#        `in` on a list                   O(n)
#        heap push / pop                  O(log n)

print("TUTORIAL.py: every example passed.")

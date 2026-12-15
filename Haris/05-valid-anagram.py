# Problem (LeetCode 242, Easy): Valid Anagram
# Two strings are anagrams if they use the same characters the same
# number of times. Decide if s1 and s2 are anagrams.
# Example: "potis", "stopi" -> Anagram.   "rat", "car" -> Not anagram.
#
# Approach: one dictionary. Add 1 for each char of s1, subtract 1 for each
# char of s2. They are anagrams if every count ends at 0.
# Time O(n), Space O(k) where k = number of distinct characters
# Check: code matches the statement.

s1 = "potis"
s2 = "stopi"

count = {}

for c in s1:
    count[c] = count.get(c, 0) + 1

for c in s2:
    count[c] = count.get(c, 0) - 1

is_anagram = all(v == 0 for v in count.values())

assert is_anagram

if is_anagram:
    print("Anagram")
else:
    print("Not anagram")

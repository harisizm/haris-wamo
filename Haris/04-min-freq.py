# Problem (custom, Easy): Least Frequent Character
# Count how often each character appears in a string, then report the
# smallest count and a character that has it.
# Example: "aaabbbbcddccffff" -> counts a:3 b:4 c:3 d:2 f:4, answer 2 and "d"
#
# Approach: build a frequency dictionary in one pass, then take the minimum.
# Time O(n), Space O(k) where k = number of distinct characters
# Check: code matches the statement.
# Note: on a tie, the character seen first in the string wins.

s = "aaabbbbcddccffff"

freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

min_char = min(freq, key=freq.get)
min_val = freq[min_char]

assert (min_val, min_char) == (2, "d")
print(freq)
print(min_val)
print(min_char)

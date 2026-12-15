# Problem (LeetCode 191, Easy): Number of 1 Bits
# Count how many 1 bits are in the binary form of a non-negative integer.
# Example: n = 15 (binary 1111) -> 4
#
# Approach: n & (n - 1) switches off the lowest 1 bit. Repeat until n is 0
# and count the repeats.
# Time O(number of 1 bits), Space O(1)
# Check: code matches the statement for n >= 0.
# Limit: a negative n never reaches 0 in Python, so the loop would not end.

n = 15

count = 0

while n:
    count+=1
    n &= (n-1)

assert count == 4
print(count)

# Problem (LeetCode 371, Medium): Sum of Two Integers
# Add two integers without using + or -.
# Example: a = 1, b = 2 -> 3.   a = -2, b = 3 -> 1
#
# Approach: a ^ b adds the bits but ignores carries. (a & b) << 1 is the
# carries, moved to where they belong. Repeat until no carry is left.
# Python integers have no fixed size, so MASK keeps everything to 32 bits
# like other languages. The last line turns a 32-bit pattern with the sign
# bit set back into a negative Python number.
# Time O(32) = O(1), Space O(1)
# Check: code matches the statement, including negative numbers.

class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF

        while b != 0:
            carry = (a & b) << 1
            a = (a ^ b) & MASK
            b = carry & MASK

        return a if a <= MAX_INT else ~(a ^ MASK)


assert Solution().getSum(1, 2) == 3
assert Solution().getSum(-2, 3) == 1
assert Solution().getSum(-1, -1) == -2
print(Solution().getSum(1, 2))

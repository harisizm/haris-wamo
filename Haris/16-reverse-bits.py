# Problem (LeetCode 190, Easy): Reverse Bits
# Reverse the 32 bits of an unsigned integer.
# Example: 43261596  (00000010100101000001111010011100)
#       -> 964176192 (00111001011110000010100101000000)
#
# Approach: 32 times, take the lowest bit of n (n & 1) and push it onto
# the right end of result. Shifting result left first makes room for it.
# Time O(32) = O(1), Space O(1)
# Check: code matches the statement.

class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0

        for _ in range(32):
            result <<= 1
            result |= (n & 1)
            n >>= 1

        return result


assert Solution().reverseBits(43261596) == 964176192
print(Solution().reverseBits(43261596))

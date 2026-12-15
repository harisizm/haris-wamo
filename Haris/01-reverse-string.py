# Problem (LeetCode 344, Easy): Reverse String
# Reverse a list of characters in place, using no extra list.
# Example: ["h","e","l","l","o"] -> ["o","l","l","e","h"]
#
# Approach: two pointers, one at each end. Swap, then move both inward
# until they meet.
# Time O(n), Space O(1)
# Check: code matches the statement.

class Solution:
    def reverseString(self, s: list[str]) -> None:
        left = 0
        right = len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]

            left += 1
            right -= 1


s = ["h", "e", "l", "l", "o"]
Solution().reverseString(s)
assert s == ["o", "l", "l", "e", "h"]
print(s)

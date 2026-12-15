# Problem (LeetCode 647, Medium): Palindromic Substrings
# Count the substrings that read the same forwards and backwards. The
# same text at different positions counts separately.
# Example: "abc" -> 3 ("a", "b", "c").   "aaa" -> 6
#
# Approach: every palindrome has a centre. Try each centre and expand
# outward while the two ends match. A centre is either one character
# (odd length) or the gap between two characters (even length).
# Time O(n^2), Space O(1)
# Check: code matches the statement.

class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def expand(left, right):
            nonlocal count

            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1

        for i in range(len(s)):
            # Odd-length palindromes
            expand(i, i)

            # Even-length palindromes
            expand(i, i + 1)

        return count


assert Solution().countSubstrings("abc") == 3
assert Solution().countSubstrings("aaa") == 6
print(Solution().countSubstrings("aaa"))

# Problem (LeetCode 125, Easy): Valid Palindrome
# Lowercase every letter and drop everything that is not a letter or a
# digit. Decide if what is left reads the same forwards and backwards.
# Example: "A man, a plan, a canal: Panama" -> True ("amanaplanacanalpanama")
#          "race a car" -> False ("raceacar")
#
# Approach: two pointers, one at each end. Skip characters that are not
# letters or digits, compare the rest in lowercase, then move both inward.
# No cleaned copy of the string is built.
# Time O(n), Space O(1)
# Check: code matches the statement. Digits count ("0P" -> False), "_" does
# not, and a string with nothing left to compare (" ") is True.

class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1
            elif not s[right].isalnum():
                right -= 1
            elif s[left].lower() != s[right].lower():
                return False
            else:
                left += 1
                right -= 1

        return True


assert Solution().isPalindrome("A man, a plan, a canal: Panama")
assert not Solution().isPalindrome("race a car")
assert Solution().isPalindrome(" ")
assert not Solution().isPalindrome("0P")
print(Solution().isPalindrome("A man, a plan, a canal: Panama"))

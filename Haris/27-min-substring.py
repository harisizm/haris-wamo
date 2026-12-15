# Problem (LeetCode 76, Hard): Minimum Window Substring
# Return the shortest substring of s that contains every character of t,
# counting repeats. Return "" if there is none.
# Example: s = "ADOBECODEBANC", t = "ABC" -> "BANC"
#
# Approach: sliding window. Grow the window to the right until it holds
# everything in t, then shrink it from the left while it still does,
# recording the shortest window seen. `have` counts how many distinct
# characters of t are fully covered, so the check is O(1).
# Time O(len(s) + len(t)), Space O(distinct characters)
# Check: code matches the statement.
# Changed from the original: `need` is built with a plain dictionary
# and not collections.Counter, so this file needs no import.

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""

        need = {}
        for char in t:
            need[char] = need.get(char, 0) + 1

        window = {}

        have = 0
        need_count = len(need)

        left = 0
        min_len = float("inf")
        result = ""

        for right in range(len(s)):
            char = s[right]

            window[char] = window.get(char, 0) + 1

            if char in need and window[char] == need[char]:
                have += 1

            while have == need_count:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    result = s[left:right + 1]

                left_char = s[left]
                window[left_char] -= 1

                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1

                left += 1

        return result


assert Solution().minWindow("ADOBECODEBANC", "ABC") == "BANC"
assert Solution().minWindow("a", "aa") == ""
print(Solution().minWindow("ADOBECODEBANC", "ABC"))

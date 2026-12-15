# Problem (LeetCode 11, Medium): Container With Most Water
# height[i] is the height of a vertical line at position i. Pick two
# lines; with the x-axis they form a container. Return the most water one
# can hold: width * the shorter of the two lines.
# Example: [1,8,6,2,5,4,8,3,7] -> 49 (lines 8 and 7, width 7)
#
# Approach: start with the widest container (both ends). Moving the
# taller line inward can never help, because the shorter line still caps
# the height. So always move the shorter line.
# Time O(n), Space O(1)
# Check: code matches the statement.

class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        max_water = 0

        while left < right:
            width = right - left
            h = min(height[left], height[right])

            max_water = max(max_water, width * h)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_water


assert Solution().maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
print(Solution().maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))

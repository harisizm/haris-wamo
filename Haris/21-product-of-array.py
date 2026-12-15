# Problem (LeetCode 238, Medium): Product of Array Except Self
# Return a list where result[i] is the product of every number except
# nums[i]. Division is not allowed, and it must run in O(n).
# Example: [1, 2, 3, 4] -> [24, 12, 8, 6]
#
# Approach: result[i] = (product of everything left of i) * (product of
# everything right of i). First pass fills in the left products, second
# pass (going backwards) multiplies in the right products.
# Time O(n), Space O(1) extra (the output list does not count)
# Check: code matches the statement, including lists that contain 0.

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        result = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            result[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result


assert Solution().productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
assert Solution().productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
print(Solution().productExceptSelf([1, 2, 3, 4]))

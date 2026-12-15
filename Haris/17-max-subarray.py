# Problem (LeetCode 53, Medium): Maximum Subarray
# Find the contiguous run of numbers with the largest sum; return the sum.
# Example: [-2,1,-3,4,-1,2,1,-5,4] -> 6 (from [4,-1,2,1])
#
# Approach (Kadane's algorithm): at each number choose the better of
# "extend the current run" or "start a new run here". Track the best run.
# Time O(n), Space O(1)
# Check: code matches the statement. Works when every number is negative,
# because both variables start at nums[0] and not at 0.

nums = [-2,1,-3,4,-1,2,1,-5,4]

curr_sum = nums[0]
max_sum = nums[0]

for i in range(1, len(nums)):
    curr_sum = max(nums[i], curr_sum + nums[i])
    max_sum = max(max_sum, curr_sum)

assert max_sum == 6
print(max_sum)

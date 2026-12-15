# Problem (LeetCode 1, Easy): Two Sum
# Given a list of numbers and a target, find indices of two numbers that
# add up to the target.
# Example: nums = [3, 4, 5, 6, 2], target = 7 -> [0, 1] (3 + 4)
#
# Approach: walk the list once. For each number, the partner we need is
# target - number. A dictionary of value -> index tells us in O(1) if that
# partner was already seen.
# Time O(n), Space O(n)
# Check: this code collects EVERY matching pair, so it prints
# [[0, 1], [2, 4]]. LeetCode asks for one pair only: there, return
# [hmap[diff], i] at the first match instead of appending.

nums = [3, 4, 5, 6, 2]
target = 7

hmap = {}
ans = []

for i, num in enumerate(nums):
    diff = target - num
    if diff in hmap:
        ans.append([hmap[diff], i])
    hmap[num] = i

assert ans == [[0, 1], [2, 4]]
print(ans)

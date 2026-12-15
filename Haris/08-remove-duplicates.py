# Problem (LeetCode 26, Easy): Remove Duplicates from Sorted Array
# The list is sorted. Remove repeated values in place so each value
# appears once, keeping the order.
# Example: [0,1,2,2,3,4,4,5,6,7,7,8,9,9] -> [0,1,2,3,4,5,6,7,8,9]
#
# Approach: i is the last unique value kept. j scans ahead; when arr[j]
# differs from arr[i], it is a new value, so store it at i + 1.
# Time O(n), Space O(1)
# Check: code matches the statement. It only works on a SORTED list.
# Note: LeetCode wants the count of unique values returned, which is i + 1.

arr = [0, 1, 2, 2, 3, 4, 4, 5, 6, 7, 7, 8, 9, 9]

i = 0

for j in range(1, len(arr)):
    if arr[i] != arr[j]:
        i += 1
        arr[i] = arr[j]

arr = arr[:i+1]

assert arr == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(arr)

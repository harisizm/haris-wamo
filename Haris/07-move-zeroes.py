# Problem (LeetCode 283, Easy): Move Zeroes
# Move every 0 to the end of the list, in place, keeping the other
# numbers in their original order.
# Example: [1,0,2,0,3,4,0,5,6,7] -> [1,2,3,4,5,6,7,0,0,0]
#
# Approach: i marks the next slot for a non-zero number. j scans the list;
# each non-zero found is swapped into slot i.
# Time O(n), Space O(1)
# Check: code matches the statement.

arr = [1, 0, 2, 0, 3, 4, 0, 5, 6, 7]

i = 0

for j in range(len(arr)):
    if arr[j] != 0:
        arr[i], arr[j] = arr[j], arr[i]
        i += 1

assert arr == [1, 2, 3, 4, 5, 6, 7, 0, 0, 0]
print(arr)

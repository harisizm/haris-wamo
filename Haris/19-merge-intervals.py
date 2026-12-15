# Problem (LeetCode 56, Medium): Merge Intervals
# Merge all overlapping [start, end] intervals.
# Example: [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
#
# Approach: sort by start (file 02). Then each interval either starts
# after the last merged one ends (no overlap: add it) or overlaps it
# (stretch the last one's end).
# Time O(n log n), Space O(n)
# Check: code matches the statement. Touching intervals such as [1,4] and
# [4,5] are merged, which is what LeetCode expects.

def merge(intervals):
    intervals.sort(key=lambda x: x[0])

    merged = []

    for start, end in intervals:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)

    return merged


assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
assert merge([[1, 4], [4, 5]]) == [[1, 5]]
print(merge([[1, 3], [2, 6], [8, 10], [15, 18]]))

# Problem (warm-up, Easy): Sort Intervals by Start Time
# Given a list of [start, end] intervals, sort them by start.
# Example: [[1,3],[8,10],[2,6],[15,18]] -> [[1,3],[2,6],[8,10],[15,18]]
#
# Approach: built-in sort with a key that picks the start value.
# This is the first step of Merge Intervals (file 19).
# Time O(n log n), Space O(1) extra
# Check: code matches the statement.

intervals = [[1, 3], [8, 10], [2, 6], [15, 18]]

intervals.sort(key=lambda x: x[0])

assert intervals == [[1, 3], [2, 6], [8, 10], [15, 18]]
print(intervals)

# Problem (LeetCode 295, Hard): Find Median from Data Stream
# Numbers arrive one at a time. addNum stores a number; findMedian
# returns the median of everything stored so far (the middle value, or
# the average of the two middle values when the count is even).
# Example: add 1, add 2 -> median 1.5.   add 3 -> median 2
#
# Approach: two heaps. `small` holds the lower half, `large` the upper
# half, so the median is always at the tops. heapq is a min-heap only, so
# `small` stores negated numbers to act as a max-heap.
# Time: addNum O(log n), findMedian O(1).   Space O(n)
# Check: code matches the statement. findMedian on an empty stream crashes.
# Note: heapq is part of Python itself, not an external library.

import heapq

class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []

    def addNum(self, num: int) -> None:
        # Push into the lower half first
        heapq.heappush(self.small, -num)

        # Move the biggest of the lower half up, so every number in
        # `small` is <= every number in `large`
        value = -heapq.heappop(self.small)
        heapq.heappush(self.large, value)

        # Keep sizes balanced: `small` has the same count or one more
        if len(self.large) > len(self.small):
            value = heapq.heappop(self.large)
            heapq.heappush(self.small, -value)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]

        return (-self.small[0] + self.large[0]) / 2


finder = MedianFinder()
finder.addNum(1)
finder.addNum(2)
assert finder.findMedian() == 1.5
finder.addNum(3)
assert finder.findMedian() == 2
print(finder.findMedian())

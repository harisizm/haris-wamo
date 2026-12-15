"""
19  Merge Intervals   (Medium, LeetCode 56)
Read first:     TUTORIAL.py section 3 (sort with key=) and 9
Solved version: Haris/19-merge-intervals.py  (open only after a real attempt)

PROBLEM
Each interval is [start, end]. Merge every group of overlapping intervals
into one and return the result, sorted by start. Intervals that only touch,
like [1, 4] and [4, 5], also merge.

EXAMPLES
merge([[1, 3], [2, 6], [8, 10], [15, 18]])  ->  [[1, 6], [8, 10], [15, 18]]
merge([[1, 4], [4, 5]])                     ->  [[1, 5]]

YOUR FUNCTION MUST
Return a list of [start, end] lists. The input may NOT be sorted.

Test it:  python check.py 19
"""

def merge(intervals: list[list[int]]) -> list[list[int]]:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    print(merge([[1, 3], [2, 6], [8, 10], [15, 18]]))

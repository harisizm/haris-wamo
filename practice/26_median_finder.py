"""
26  Find Median from Data Stream   (Hard, LeetCode 295)
Read first:     TUTORIAL.py section 19 (heapq) and 15 (self.variables)
Solved version: Haris/26-stream-median.py  (open only after a real attempt)

PROBLEM
Numbers arrive one at a time. Build a class with two methods:
    add_num(num)    stores a number
    find_median()   returns the median of all numbers stored so far: the
                    middle one, or the average of the two middle ones when
                    the count is even

EXAMPLES
finder = MedianFinder()
finder.add_num(1)
finder.add_num(2)
finder.find_median()  ->  1.5
finder.add_num(3)
finder.find_median()  ->  2

YOUR FUNCTION MUST
find_median() is only called after at least one add_num(). Keep the class
and method names exactly as given.

Test it:  python check.py 26
"""

import heapq   # part of Python itself; you may not need it


class MedianFinder:

    def __init__(self):
        # Paper first. Then set up whatever the object needs to remember.
        pass

    def add_num(self, num: int) -> None:
        pass

    def find_median(self) -> float:
        pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    finder = MedianFinder()
    finder.add_num(1)
    finder.add_num(2)
    print(finder.find_median())

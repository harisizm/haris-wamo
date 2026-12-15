"""
20  Container With Most Water   (Medium, LeetCode 11)
Read first:     TUTORIAL.py section 12 (shape A) and 13 (running best)
Solved version: Haris/20-most-water.py  (open only after a real attempt)

PROBLEM
height[i] is the height of a vertical line at position i. Pick two lines:
together with the floor they hold water. The water held is
    (distance between the lines) * (height of the SHORTER line).
Return the most water any two lines can hold.

EXAMPLES
max_area([1, 8, 6, 2, 5, 4, 8, 3, 7])  ->  49
    lines of height 8 (index 1) and 7 (index 8): width 7 * height 7

YOUR FUNCTION MUST
Return an int. There are at least 2 lines.

Test it:  python check.py 20
"""

def max_area(height: list[int]) -> int:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))

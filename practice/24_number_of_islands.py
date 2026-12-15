"""
24  Number of Islands   (Medium, LeetCode 200)
Read first:     TUTORIAL.py section 17 (grids) and 8 (stack, use 2)
Solved version: Haris/24-number-of-islands.py  (open only after a real attempt)

PROBLEM
The grid holds "1" (land) and "0" (water). An island is a group of land
cells joined up, down, left or right (NOT diagonally). Count the islands.

EXAMPLES
[["1","1","0","0","0"],
 ["1","1","0","0","0"],
 ["0","0","1","0","0"],
 ["0","0","0","1","1"]]   ->  3

YOUR FUNCTION MUST
Return an int. The cells are TEXT "1" and "0", not numbers 1 and 0. You may
change the grid.

Test it:  python check.py 24
"""

def num_islands(grid: list[list[str]]) -> int:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    grid = [["1", "1", "0"], ["0", "1", "0"], ["0", "0", "1"]]
    print(num_islands(grid))

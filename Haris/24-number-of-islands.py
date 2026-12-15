# Problem (LeetCode 200, Medium): Number of Islands
# The grid holds "1" (land) and "0" (water). An island is land connected
# up, down, left or right. Count the islands.
# Example: the grid at the bottom of this file -> 3
#
# Approach: scan every cell. Each unvisited "1" is a new island; from it,
# flood-fill all connected land with a stack (DFS without recursion) and
# turn it to "0" so it is never counted again.
# Time O(rows * cols), Space O(rows * cols) worst case for the stack
# Check: code matches the statement.
# Note: it changes the input grid. Cells are strings ("1"), not numbers.

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        islands = 0

        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != "1":
                    continue

                islands += 1

                stack = [(r, c)]
                grid[r][c] = "0"

                while stack:
                    row, col = stack.pop()

                    for dr, dc in directions:
                        nr = row + dr
                        nc = col + dc

                        if (
                            0 <= nr < rows
                            and 0 <= nc < cols
                            and grid[nr][nc] == "1"
                        ):
                            grid[nr][nc] = "0"
                            stack.append((nr, nc))

        return islands


grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]
answer = Solution().numIslands(grid)
assert answer == 3
print(answer)

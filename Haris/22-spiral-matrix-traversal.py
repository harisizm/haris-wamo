# Problem (LeetCode 54, Medium): Spiral Matrix
# Return all elements of a matrix in clockwise spiral order, starting at
# the top-left.
# Example: [[1,2,3],[4,5,6],[7,8,9]] -> [1,2,3,6,9,8,7,4,5]
#
# Approach: keep four boundaries (top, bottom, left, right). Walk one
# side, then pull that boundary inward. The two `if` checks stop a single
# leftover row or column from being read twice.
# Time O(rows * cols), Space O(1) extra
# Check: code matches the statement, including non-square matrices.

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        result = []

        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        while top <= bottom and left <= right:

            # Left -> Right
            for col in range(left, right + 1):
                result.append(matrix[top][col])

            top += 1

            # Top -> Bottom
            for row in range(top, bottom + 1):
                result.append(matrix[row][right])

            right -= 1

            # Right -> Left
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])

                bottom -= 1

            # Bottom -> Top
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])

                left += 1

        return result


assert Solution().spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
assert Solution().spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
print(Solution().spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))

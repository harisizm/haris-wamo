# Problem (LeetCode 124, Hard): Binary Tree Maximum Path Sum
# A path is any chain of connected nodes; it does not have to pass
# through the root or reach a leaf. Return the largest sum of node values
# on any path. A path has at least one node.
# Example: tree [-10, 9, 20, null, null, 15, 7] -> 42 (15 + 20 + 7)
#
# Approach: DFS. For each node work out two different things:
#   1. the best path that BENDS at this node (left + node + right); this
#      can be the final answer, so compare it with max_sum
#   2. the best path that continues UP to the parent; it can use only one
#      side, so return node + the better side
# A side with a negative sum is dropped (max with 0).
# Time O(n), Space O(height of the tree) for recursion
# Check: code matches the statement, including all-negative trees.

class Solution:
    def maxPathSum(self, root):
        self.max_sum = float("-inf")

        def dfs(node):
            if not node:
                return 0

            left_gain = max(dfs(node.left), 0)
            right_gain = max(dfs(node.right), 0)

            # Best path passing through this node
            current_path = node.val + left_gain + right_gain

            self.max_sum = max(self.max_sum, current_path)

            # Return the best one-sided path upward
            return node.val + max(left_gain, right_gain)

        dfs(root)

        return self.max_sum


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


root = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
assert Solution().maxPathSum(root) == 42
assert Solution().maxPathSum(TreeNode(-3)) == -3
print(Solution().maxPathSum(root))

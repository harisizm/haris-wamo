r"""
28  Binary Tree Maximum Path Sum   (Hard, LeetCode 124)
Read first:     TUTORIAL.py section 14 (recursion) and 15 (self.variables)
Solved version: Haris/28-binary-tree-maximum-path-sum.py  (open only after a real attempt)

PROBLEM
A path is any chain of connected nodes in the tree. It does not have to go
through the root or end at a leaf, but it cannot fork. Return the largest
sum of node values on any path (a path has at least one node).

EXAMPLES
      -10
      /  \
     9    20
         /  \
        15    7         ->  42     path 15 -> 20 -> 7

YOUR FUNCTION MUST
Return an int. The tree has at least one node. Values can be negative.

Test it:  python check.py 28
"""

class TreeNode:
    # How the test platform (and LeetCode) defines a binary tree node.
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_path_sum(root: TreeNode | None) -> int:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    root = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(max_path_sum(root))

"""
14  Delete the Middle Node   (Medium, LeetCode 2095)
Read first:     TUTORIAL.py section 16 (slow and fast pointers)
Solved version: Haris/14-remove-middle-node.py, Haris/15-delete-middle-node-function.py  (open only after a real attempt)

PROBLEM
Delete the middle node of a linked list and return the head. For a list of
n nodes, the middle is index n // 2 (counting from 0).

EXAMPLES
1 -> 3 -> 4 -> 7 -> 1 -> 2 -> 6   (n = 7, middle index 3: the 7)
becomes 1 -> 3 -> 4 -> 1 -> 2 -> 6
1 -> 2 -> 3 -> 4   (n = 4, middle index 2: the 3)   becomes 1 -> 2 -> 4
A single node: return None (the list becomes empty).

YOUR FUNCTION MUST
Return the head of the changed list. head is never None.

Test it:  python check.py 14
"""

class ListNode:
    # How the test platform (and LeetCode) defines a linked-list node.
    # Your solved file calls it Node and the value .data; same idea.
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def delete_middle(head: ListNode | None) -> ListNode | None:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
    node = delete_middle(head)
    while node:
        print(node.val, end=" ")
        node = node.next
    print()

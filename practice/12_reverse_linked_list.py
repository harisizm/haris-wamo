"""
12  Reverse Linked List   (Easy, LeetCode 206)
Read first:     TUTORIAL.py section 16 (linked lists)
Solved version: Haris/12-reverse-linked-list.py  (open only after a real attempt)

PROBLEM
Given the head (first node) of a linked list, reverse the list and return
the new head.

EXAMPLES
1 -> 2 -> 3 -> 4 -> 5   becomes   5 -> 4 -> 3 -> 2 -> 1
head None (empty list) -> return None

YOUR FUNCTION MUST
Return the new head node (or None for an empty list). Do not build new
nodes; change the .next pointers.

Test it:  python check.py 12
"""

class ListNode:
    # How the test platform (and LeetCode) defines a linked-list node.
    # Your solved file calls it Node and the value .data; same idea.
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head: ListNode | None) -> ListNode | None:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    head = ListNode(1, ListNode(2, ListNode(3)))
    node = reverse_list(head)
    while node:
        print(node.val, end=" ")
        node = node.next
    print()

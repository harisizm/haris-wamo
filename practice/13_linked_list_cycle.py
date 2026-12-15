"""
13  Linked List Cycle   (Easy, LeetCode 141)
Read first:     TUTORIAL.py section 7 (sets) and 16
Solved version: Haris/13-detect-cycle-linkedList.py  (open only after a real attempt)

PROBLEM
Return True if the linked list has a cycle: some node's .next points back
to an earlier node, so walking the list would never end.

EXAMPLES
3 -> 2 -> 0 -> -4 -> (back to the 2)   ->  True
1 -> 2 -> 3 -> None                     ->  False

YOUR FUNCTION MUST
Return True or False. head can be None (empty list). Careful: a plain
"walk until None" loop never ends on a list with a cycle.

Test it:  python check.py 13
"""

class ListNode:
    # How the test platform (and LeetCode) defines a linked-list node.
    # Your solved file calls it Node and the value .data; same idea.
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head: ListNode | None) -> bool:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    a, b, c = ListNode(1), ListNode(2), ListNode(3)
    a.next, b.next, c.next = b, c, b      # c points back to b
    print(has_cycle(a))

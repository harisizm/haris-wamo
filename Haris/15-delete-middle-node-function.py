# Problem (LeetCode 2095, Medium): Delete the Middle Node of a Linked List
# Same problem as file 14, written as a reusable function that returns
# the head of the new list.
# Example: 10 -> 20 -> 30 -> 40 -> 50 becomes 10 -> 20 -> 40 -> 50
#
# Approach: slow moves 1 step, fast moves 2, prev trails behind slow.
# When fast reaches the end, slow is the middle; unlink it through prev.
# Time O(n), Space O(1)
# Check: code matches the statement, including 0, 1 and 2 node lists.
# Note: the original file was named "remove-middle-circular", but this is
# for a normal list. On a circular list `fast` never becomes None, so the
# loop would never end.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

node1 = Node(10)
node2 = Node(20)
node3 = Node(30)
node4 = Node(40)
node5 = Node(50)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

def delete_middle(head):
    if head is None:
        return None

    if head.next is None:
        return None

    slow = head
    fast = head
    prev = None

    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    prev.next = slow.next

    return head


def to_list(head):
    values = []
    while head:
        values.append(head.data)
        head = head.next
    return values


assert to_list(delete_middle(node1)) == [10, 20, 40, 50]
assert delete_middle(None) is None
assert delete_middle(Node(1)) is None

two = Node(1)
two.next = Node(2)
assert to_list(delete_middle(two)) == [1]

print(to_list(node1))

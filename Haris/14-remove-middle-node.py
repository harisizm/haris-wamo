# Problem (LeetCode 2095, Medium): Delete the Middle Node of a Linked List
# Delete the middle node. For n nodes the middle is index n // 2 (0-based).
# Example: 10 -> 20 -> 30 -> 40 -> 50 becomes 10 -> 20 -> 40 -> 50
#
# Approach: slow moves 1 step, fast moves 2. When fast reaches the end,
# slow is on the middle. `prev` trails one node behind slow so we can
# unlink slow with prev.next = slow.next.
# Time O(n), Space O(1)
# Check: FIXED. The original did slow.next = slow.next.next, which deleted
# the node AFTER the middle (40, not 30) and crashed on 1 or 2 nodes.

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

head = node1

if head.next is None:
    # A single node is its own middle, so the list becomes empty
    head = None
else:
    prev = None
    slow = head
    fast = head

    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    prev.next = slow.next

values = []
current = head
while current:
    values.append(current.data)
    current = current.next

assert values == [10, 20, 40, 50]
print(values)

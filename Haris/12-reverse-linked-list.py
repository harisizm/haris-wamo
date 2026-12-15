# Problem (LeetCode 206, Easy): Reverse Linked List
# Reverse a singly linked list and return the new head.
# Example: 10 -> 20 -> 30 -> 40 -> 50 becomes 50 -> 40 -> 30 -> 20 -> 10
#
# Approach: walk the list and point each node back at the previous one.
# Save current.next first, because the link is about to be overwritten.
# Time O(n), Space O(1)
# Check: code matches the statement.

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

prev = None
current = node1

while current:
    next_node = current.next
    current.next = prev
    prev = current
    current = next_node

head = prev

values = []
while head:
    values.append(head.data)
    head = head.next

assert values == [50, 40, 30, 20, 10]
print(values)

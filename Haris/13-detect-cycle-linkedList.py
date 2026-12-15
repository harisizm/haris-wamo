# Problem (LeetCode 141, Easy): Linked List Cycle
# Decide if a linked list has a cycle, meaning some node's next pointer
# leads back to an earlier node.
# Example: 10 -> 20 -> 30 -> 40 -> 50 -> back to 20 -> "cycle detected"
#
# Approach: remember every node visited in a set. Reaching a node that is
# already in the set means we looped.
# Time O(n), Space O(n)
# Check: code matches the statement.
# Follow-up interviewers ask: do it in O(1) space. Use a slow pointer
# (1 step) and a fast pointer (2 steps); they meet only if there is a cycle.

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
node5.next = node2

visited = set()
current = node1
cycle = False

while current:
    if current in visited:
        cycle = True
        break

    visited.add(current)
    current = current.next

assert cycle

if cycle:
    print("cycle detected")
else:
    print("no cycle")

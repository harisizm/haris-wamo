# Problem (custom, Medium; similar to LeetCode 341): Flatten a Nested List
# A list can hold numbers or more lists, to any depth. Produce one flat
# list of the numbers in their original left-to-right order.
# Example: [1, [2, 3], [4, [5, [6]], 7, 8, [9, 10]]] -> [1, 2, ..., 10]
#
# Approach: use a stack and no recursion. A stack pops from the end, so
# items are pushed reversed to make them come out in the original order.
# A popped list is unpacked back onto the stack; a number goes to the answer.
# Time O(n), Space O(n), where n = total numbers plus lists
# Check: code matches the statement.

arr = [1, [2, 3], [4, [5, [6]], 7, 8, [9, 10]]]

flattened = []

stack = arr[::-1]

while stack:
    item = stack.pop()
    if type(item) == list:
        stack.extend(item[::-1])
    else:
        flattened.append(item)

assert flattened == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(flattened)

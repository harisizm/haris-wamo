# Problem (LeetCode 20, Easy): Valid Parentheses
# A string of ( ) { } [ ] is valid if every opening bracket is closed by
# the same type of bracket, in the correct order.
# Example: "([{}])()[]{}" -> Valid.   "](())}{]" -> Invalid.
#
# Approach: push opening brackets on a stack. On a closing bracket, pop
# the top and check it is the matching type. At the end the stack must be
# empty. The `else` on the `for` runs only if the loop did not `break`.
# Time O(n), Space O(n)
# Check: code matches the statement.
# Note: `str` is a second sample (an invalid one); swap it into the loop
# to test it. It also hides Python's built-in str().

str = "](())}{]"
str2 = "([{}])()[]{}"

stack = []

for char in str2:
    if char in "({[":
        stack.append(char)
    else:
        if not stack:
            print("Invalid")
            break
        top = stack.pop()
        if (top == '(' and char != ')') or (top == '{' and char != '}') or (top == '[' and char != ']'):
            print("Invalid")
            break
else:
    if stack:
        print("Invalid")
    else:
        print("Valid")

"""
11  Valid Parentheses   (Easy, LeetCode 20)
Read first:     TUTORIAL.py section 8 (stack, use 1)
Solved version: Haris/11-valid-parenthesis.py  (open only after a real attempt)

PROBLEM
s contains only the characters ( ) [ ] { }. It is valid when every opening
bracket is closed by the same type of bracket, in the right order.

EXAMPLES
is_valid("()[]{}")  ->  True
is_valid("([)]")    ->  False     closed in the wrong order
is_valid("{[]}")    ->  True

YOUR FUNCTION MUST
Return True or False, not the text "Valid". s has at least 1 character.

Test it:  python check.py 11
"""

def is_valid(s: str) -> bool:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    print(is_valid("()[]{}"))

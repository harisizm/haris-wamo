"""
29  Valid Palindrome   (Easy, LeetCode 125)
Read first:     TUTORIAL.py section 5 (strings) and 12 (shape A)
Solved version: Haris/29-valid-palindrome.py  (open only after a real attempt)

PROBLEM
Decide if s is a palindrome (reads the same forwards and backwards) after
you make every letter lowercase and remove everything that is not a letter
or a digit.

EXAMPLES
is_palindrome("A man, a plan, a canal: Panama")  ->  True
    cleaned: "amanaplanacanalpanama"
is_palindrome("race a car")                      ->  False
    cleaned: "raceacar"

YOUR FUNCTION MUST
Return True or False. Useful string tools: ch.isalnum() (is it a letter or
digit?) and ch.lower(). A string with nothing left after cleaning counts as
a palindrome.

Test it:  python check.py 29
"""

def is_palindrome(s: str) -> bool:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    print(is_palindrome("A man, a plan, a canal: Panama"))

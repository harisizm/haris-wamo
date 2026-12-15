"""
04  Least Frequent Character   (Easy, custom problem)
Read first:     TUTORIAL.py section 6 (Pattern A: counting)
Solved version: Haris/04-min-freq.py  (open only after a real attempt)

PROBLEM
Count how often each character appears in s. Return the character that
appears the FEWEST times. If several are tied, return the one that appears
first in s.

EXAMPLES
least_frequent("aaabbbbcddccffff")  ->  "d"    (a:3 b:4 c:3 d:2 f:4)
least_frequent("bbaa")              ->  "b"    (tie, and b comes first)

YOUR FUNCTION MUST
Return a single character (a str). s is never empty. Upper and lower case
are different characters.

Test it:  python check.py 04
"""

def least_frequent(s: str) -> str:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    print(least_frequent("aaabbbbcddccffff"))

"""
10  Reverse and Encode Vowels   (Easy, custom problem)
Read first:     TUTORIAL.py section 6 (Pattern C: lookup table) and 4 (slicing)
Solved version: Haris/10-encode.py  (open only after a real attempt)

PROBLEM
Reverse the string, then replace every lowercase vowel with the next vowel
in the cycle  a -> e -> i -> o -> u -> a. Every other character, capital
vowels included, stays the same.

EXAMPLES
encode("education")  ->  "nuotecadi"
    reversed: "noitacude", then o->u, i->o, a->e, u->a, e->i

YOUR FUNCTION MUST
Return the new string.

Test it:  python check.py 10
"""

def encode(text: str) -> str:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    print(encode("education"))

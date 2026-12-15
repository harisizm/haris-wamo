"""
21  Product of Array Except Self   (Medium, LeetCode 238)
Read first:     TUTORIAL.py section 9 (counting down with range)
Solved version: Haris/21-product-of-array.py  (open only after a real attempt)

PROBLEM
Return a list where answer[i] is the product of every number in nums
EXCEPT nums[i]. Division is not allowed.

EXAMPLES
product_except_self([1, 2, 3, 4])  ->  [24, 12, 8, 6]
    24 = 2*3*4,  12 = 1*3*4,  8 = 1*2*4,  6 = 1*2*3

YOUR FUNCTION MUST
Return a new list of the same length. Do not use / or //; the checker
looks for them. nums has at least 2 numbers.

Test it:  python check.py 21
"""

def product_except_self(nums: list[int]) -> list[int]:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    print(product_except_self([1, 2, 3, 4]))

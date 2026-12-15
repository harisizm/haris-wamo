"""
08  Remove Duplicates from Sorted Array   (Easy, LeetCode 26)
Read first:     TUTORIAL.py section 12 (two pointers, shape B)
Solved version: Haris/08-remove-duplicates.py  (open only after a real attempt)

PROBLEM
nums is SORTED. Remove the repeated values IN PLACE so each value appears
once, in order, at the front of nums. Return k, the number of unique
values. Whatever is left after the first k positions does not matter.

EXAMPLES
nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
remove_duplicates(nums)  ->  5
nums now starts with [0, 1, 2, 3, 4]

YOUR FUNCTION MUST
Return k (an int), and leave the k unique values at the front of nums.
nums has at least 1 item.

Test it:  python check.py 08
"""

def remove_duplicates(nums: list[int]) -> int:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates(nums)
    print(k, nums[:k])

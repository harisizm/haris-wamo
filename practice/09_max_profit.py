"""
09  Best Time to Buy and Sell Stock   (Easy, LeetCode 121)
Read first:     TUTORIAL.py section 13 (running best)
Solved version: Haris/09-max-profit.py  (open only after a real attempt)

PROBLEM
prices[i] is a stock's price on day i. Buy on one day and sell on a
LATER day. Return the biggest profit you can make, or 0 if you cannot make
any profit.

EXAMPLES
max_profit([7, 1, 5, 3, 6, 4])  ->  5     buy at 1, sell at 6
max_profit([7, 6, 4, 3, 1])     ->  0     price only falls

YOUR FUNCTION MUST
Return an int. prices has at least 1 day. One test has 50,000 days, so
a loop inside a loop is too slow: find a one-loop idea.

Test it:  python check.py 09
"""

def max_profit(prices: list[int]) -> int:
    # Paper first. Then write your code here.
    pass


if __name__ == "__main__":
    # Try your own inputs here. The tests ignore this part.
    print(max_profit([7, 1, 5, 3, 6, 4]))

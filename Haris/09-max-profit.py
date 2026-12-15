# Problem (LeetCode 121, Easy): Best Time to Buy and Sell Stock
# days[i] is the price on day i. Buy on one day and sell on a later day.
# Return the best profit, or 0 if no profit is possible.
# Example: [7, 1, 5, 3, 6, 4] -> 5 (buy at 1, sell at 6)
#
# Approach: remember the lowest price seen so far. For each day, the best
# sale today is today's price minus that lowest price.
# Time O(n), Space O(1)
# Check: code matches the statement. An empty list would crash on days[0].

days = [7, 1, 5, 3, 6, 4]

max_profit = 0
min_price = days[0]

for price in days:
    min_price = min(min_price, price)
    max_profit = max(max_profit, price - min_price)

assert max_profit == 5
print(max_profit)

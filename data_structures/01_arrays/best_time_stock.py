"""
LC 121 Best Time to Buy and Sell Stock
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

prices[i] = price on day i. Buy on one day, sell on a LATER day.
Return the max profit, or 0 if no profit is possible.

Run:  python3 data_structures/01_arrays/best_time_stock.py
"""


def max_profit_brute(prices):
    max_profit = 0
    for ind, x in enumerate(prices):
        for j in range(ind+1, len(prices)):
            if prices[j]-x > max_profit:
                max_profit = prices[j]-x
    
    return max_profit


def max_profit(prices):
    max_proft = 0
    L = prices[0]
    for x in prices:
        if x < L:
            L=x
        elif x-L > max_proft:
            max_proft = x-L
        
    return max_proft
    


# Brute force    -> Time: O(n^2)  Space: O(1)
# Sliding window -> Time: O(n)  Space: O(1)


TESTS = [
    ([7, 1, 5, 3, 6, 4], 5),
    ([7, 6, 4, 3, 1], 0),
    ([1], 0),
    ([2, 4, 1], 2),
    ([3, 3, 3], 0),
    ([1, 2], 1),
    ([2, 1, 2, 1, 0, 1, 2], 2),
]

if __name__ == "__main__":
    passed, total = 0, 0
    for fn in (max_profit_brute, max_profit):
        print(f"--- {fn.__name__}")
        for prices, expected in TESTS:
            got = fn(list(prices))
            ok = got == expected
            passed += ok
            total += 1
            print(f"{'✅' if ok else '❌'} {fn.__name__}({prices}) = {got}, expected {expected}")
    print(f"\n{passed}/{total} passed")

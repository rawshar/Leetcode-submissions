class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = prices[0]
        profit = -1
        for p in prices:
            min_price=min(min_price,p)
            profit = max(profit, (p-min_price))
        return profit
        
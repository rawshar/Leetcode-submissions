'''
choosing a single day to buy one stock and 
choosing a different day in the future to sell that stock.

Return the maximum profit, else return 0

time complexity is :o(n)
'''


class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        lowest=prices[0]
        max_profit = 0
        for p in prices:
            if p<lowest:
                lowest=p
            else:
                max_profit = max(max_profit,p-lowest)
        return max_profit
            
        
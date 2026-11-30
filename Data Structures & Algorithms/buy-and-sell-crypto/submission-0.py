class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_price = float('inf')
        for i in prices:
            if i < min_price:
                min_price = i
            curr_profit = i - min_price
            if curr_profit > max_profit:
                max_profit = curr_profit
        return max_profit
        
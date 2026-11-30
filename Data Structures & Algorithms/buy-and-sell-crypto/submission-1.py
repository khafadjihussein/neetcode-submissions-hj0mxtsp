class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')
        max_price = 0
        for price in prices:
            min_price = min(price, min_price)
            max_price = max(price, max_price)
            profit = max_price - min_price
            max_profit = max(profit, 0)
        return max_profit

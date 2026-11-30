class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """strategy is to scan the following array, if there is a small number
        followed by a big number then make that exchange only if a smaller number
        follows it or if its the biggest number in the chain"""
        n = len(prices)
        profit = 0
        for i in range(1, n):
            if prices[i] > prices[i-1]:
                profit += prices[i] - prices[i-1]
        return profit


        
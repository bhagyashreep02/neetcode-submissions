class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        least = prices[0]

        for i in range(len(prices)):
            least = min(least, prices[i])
            profit = max(profit, prices[i]-least)
        return profit
            

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0

        profit = 0
        buy = prices[0]

        for p in prices[1:]:
            profit = max(profit, p - buy)

            if p < buy:
                buy = p
        
        return profit
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = float('inf')
        prof = 0
        for price in prices:
            if price < buy:
                buy = price
            elif price - buy > prof:
                prof = price - buy
        return prof
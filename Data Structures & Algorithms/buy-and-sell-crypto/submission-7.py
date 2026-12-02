class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        best = 0
        for price in prices:
            if price < buy:
                buy = price                       # cheaper day → buy here instead
            else:
                best = max(best, price - buy)     # profit if I sold today
        return best


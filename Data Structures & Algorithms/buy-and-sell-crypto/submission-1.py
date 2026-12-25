class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        maxp = 0

        while l < r and r < len(prices):
            if prices[r] > prices[l]:
                maxp = max(maxp, prices[r] - prices[l])
            else:
                l = r
            r += 1
        return maxp
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0 
        r = len(heights) - 1
        maxwater = 0

        cur = 0

        while l < r:
            maxwater = max(maxwater,  (r-l) * min(heights[r], heights[l]))
            if heights[r] < heights[l]:
                r -= 1
            else:
                l += 1
        return maxwater
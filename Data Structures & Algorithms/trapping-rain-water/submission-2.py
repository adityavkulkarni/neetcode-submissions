class Solution:
    def trap(self, height: List[int]) -> int:
        water = 0
        
        for cur in range(len(height)):
            ml = mr = height[cur]
            trapl = trapr = 0
            for l in range(cur):
                if height[l] > ml:
                    ml = height[l]
                    trapl = 1
            for r in range(cur, len(height)):
                if height[r] > mr:
                    mr = height[r]
                    trapr = 1
            if trapl and trapr:
                water += (min(ml, mr) - height[cur])
        return water
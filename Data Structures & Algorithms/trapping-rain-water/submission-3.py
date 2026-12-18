class Solution:
    def trap(self, height: List[int]) -> int:
        maxL = [0] * len(height)
        maxR = [0 ] * len(height)
        water = [0] * len(height)
        maxL[0] = height[0]
        maxR[-1] = height[-1]
        
        for i in range(1, len(height)):
            maxL[i] = max(maxL[i-1], height[i])
        for i in range(len(height)-2, 0, -1):
            maxR[i] = max(maxR[i+1], height[i])

        for i in range(len(height)):
            water[i] = min(maxL[i], maxR[i]) - height[i]

        return sum(water)
        
        
        '''
        O(n^2)
        water = 0
        print(len(height))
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
        '''
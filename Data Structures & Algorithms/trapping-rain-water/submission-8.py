class Solution:
    def trap(self, height: List[int]) -> int:
        ml = height[0]
        mr = height[len(height)-1]
        l = 0
        r = len(height)-1
        water = 0

        while l < r:
            if ml < mr:
                l += 1
                water += max(0, ml - height[l])
                ml = max(ml, height[l])
            else:
                r -= 1
                water += max(0, mr - height[r])
                mr = max(mr, height[r])
        return water


















        '''# O(n) time, O(1)space

        maxL= height[0]
        maxR= height[-1]
        L=0
        R=len(height) - 1
        water = 0

        while L < R:
            if maxL <= maxR:
                L += 1
                water += max(0, maxL-height[L])
                maxL = max(maxL, height[L])
            else:
                R -= 1
                water += max(0, maxR-height[R])
                maxR = max(maxR, height[R])
        return water'''
        '''
        O(n) time and space
        maxL = [0] * len(height)
        maxR = [0 ] * len(height)
        water = 0
        maxL[0] = height[0]
        maxR[-1] = height[-1]
        
        for i in range(1, len(height)):
            maxL[i] = max(maxL[i-1], height[i])
        for i in range(len(height)-2, -1, -1):
            maxR[i] = max(maxR[i+1], height[i])

        for i in range(len(height)):
            water += min(maxL[i], maxR[i]) - height[i]

        return water
        '''
        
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
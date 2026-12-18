class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        l = 0
        r = n-1
        added = 0
        lmax = height[l]
        rmax = height[r]
        while l<r:
            if lmax <= rmax:
                l += 1
                lmax = max(height[l], lmax)
                added += lmax-height[l]
            else:
                r -= 1
                rmax = max(height[r], rmax)
                added += rmax - height[r]

        return added
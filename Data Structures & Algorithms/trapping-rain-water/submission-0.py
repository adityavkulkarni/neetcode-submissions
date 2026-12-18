class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left = [0] * n
        right = [0] * n
        min_LR = [0] * n
        for i in range(1, n):
            left[i] = max(left[i-1], height[i-1])
            right[n-i-1] = max(right[n-i], height[n-i])

        added = 0
        for i in range(0, n):
            capacity = min(left[i], right[i]) - height[i]
            added += capacity if capacity > 0 else 0
        return added
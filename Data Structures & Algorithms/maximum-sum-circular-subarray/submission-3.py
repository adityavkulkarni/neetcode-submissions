class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        maxS = nums[0]
        minS = nums[0]
        maxC = 0
        minC = 0
        for n in nums:
            maxC = max(maxC, 0)
            minC = min(minC, 0)
            maxC += n
            minC += n
            maxS = max(maxC, maxS)
            minS = min(minC, minS)

        if maxS < 0:
            return maxS
        return max(maxS, sum(nums) - minS)
        
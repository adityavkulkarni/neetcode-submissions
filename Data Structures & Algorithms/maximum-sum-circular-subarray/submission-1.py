class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        mSum = nums[0]
        cur = 0
        minSum = nums[0]
        for n in nums:
            cur = max(cur, 0)
            cur += n
            mSum = max(cur, mSum)
        
        cur = 0
        minSum = nums[0]
        for n in nums:
            cur = min(cur, 0)
            cur += n
            minSum = min(cur, minSum)
        return max(mSum, sum(nums) - minSum)
        
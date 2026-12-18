class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = nums[0]
        curSum = 0
        ml, mr = 0, 0
        l, r = 0, 0
        for r in range(len(nums)):
            if curSum < 0:
                curSum = 0
                l = r
            curSum += nums[r]
            if maxSum < curSum:
                maxSum = curSum
                ml = l
                mr = r
        return sum(nums[ml:mr+1])
            
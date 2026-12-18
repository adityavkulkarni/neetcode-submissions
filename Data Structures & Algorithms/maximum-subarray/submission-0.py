class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        m = nums[0]
        c = 0
        for n in nums:
            c = max(c, 0)
            c += n
            m = max(c, m)
        return m
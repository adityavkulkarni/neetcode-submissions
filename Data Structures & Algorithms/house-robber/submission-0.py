class Solution:
    def rob(self, nums: List[int]) -> int:
        s0 = 0
        for i in range(0, len(nums), 2):
            s0 += nums[i]
        s1 = 0
        for i in range(1, len(nums), 2):
            s1 += nums[i]
        return max(
            s0, s1
        )
        
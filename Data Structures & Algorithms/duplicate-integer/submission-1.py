class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len({k: k for k in nums}) != len(nums)
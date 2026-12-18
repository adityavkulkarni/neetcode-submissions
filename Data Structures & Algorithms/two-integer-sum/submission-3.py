class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counter = {nums[i]: i for i in range(len(nums))}
        for i, n in enumerate(nums):
            if target - n in counter and counter[target - n] != i:
                return [i, counter[target - n]]
        
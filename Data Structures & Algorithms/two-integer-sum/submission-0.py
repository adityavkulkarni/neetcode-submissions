class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counter = {nums[i]: i for i in range(len(nums))}
        for n in counter:
            if target - n in counter:
                return sorted([counter[n], counter[target-n]])
        
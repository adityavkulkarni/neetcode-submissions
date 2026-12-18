class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counter = dict()
        for n in nums:
            if n in counter:
                return True
            else:
                counter[n] = 1
        return False
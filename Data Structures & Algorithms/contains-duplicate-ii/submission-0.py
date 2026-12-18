class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        L = 0
        for R in range(len(nums)):
            if R-L+1 > k:
                window.remove(nums[L])
            if nums[L] == nums[R]:
                return True
            window.add(nums[R])
        return False
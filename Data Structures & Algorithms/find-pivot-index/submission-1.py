class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix = [0]
        n = len(nums)
        for i in range(0, n):
            prefix.append(prefix[i]+nums[i])
        print(prefix)
        for i in range(n):
            if prefix[i] == prefix[n]-prefix[i+1]:
                return i
        return -1
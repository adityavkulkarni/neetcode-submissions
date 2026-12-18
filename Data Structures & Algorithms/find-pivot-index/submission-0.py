class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix = []
        suffix = []
        for i in range(len(nums)):
            print(i)
            if i == 0:
                prefix.append(nums[0])
                suffix.append(nums[-1])
            else:
                prefix.append(prefix[i-1]+nums[i])
                suffix.append(suffix[i-1]+nums[len(nums)-1-i])
            
        suffix = suffix[::-1]
        for i in range(len(nums)):
            if prefix[i] == suffix[i]:
                return i
        return -1
class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        target = sum(nums) 
        if target % k: return False
        target = target / k
        nums.sort(reverse=True)
        if nums[0] > target: return False
        ss = [0] * k

        def dfs(i):
            if i == len(nums):
                return True

            for j in range(k):
                if ss[j] + nums[i] <= target:
                    ss[j] += nums[i]
                    if dfs(i+1):
                        return True
                    ss[j] -= nums[i]
                    if ss[j] == 0:
                        break
            return False
        return dfs(0)    

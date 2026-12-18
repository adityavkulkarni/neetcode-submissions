class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        target = sum(nums) // k
        if target != (sum(nums)/k): return False
        nums.sort(reverse=True)
        ss = [0] * k

        def dfs(i):
            if (i) == len(nums):
                return True

            for j in range(k):
                if ss[j] + nums[i] <= target:
                    ss[j] += nums[i]
                    if dfs(i+1):
                        return True
                    ss[j] -= nums[i]
            return False
        return dfs(0)    

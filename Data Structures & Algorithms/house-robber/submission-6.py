class Solution:
    def rob_memo(self, nums: List[int]) -> int:
        visited = set()
        memo = [-1] * len(nums)
        def dfs(i):
            if i >= len(nums) or i in visited:
                return 0
            if memo[i] > -1:
                return memo[i]
            visited.add(i)
            memo[i] = max(dfs(i+1), nums[i] + dfs(i+2))
            visited.remove(i)
            return memo[i]
        return dfs(0)
    
    def rob(self, nums):
        if len(nums) <= 2:
            return max(nums)
        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[1], dp[0])
        for i in range(2, len(nums)):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
        return dp[-1]
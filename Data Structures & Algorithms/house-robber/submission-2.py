class Solution:
    def rob(self, nums: List[int]) -> int:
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
class Solution:
    def rob(self, nums: List[int]) -> int:
        visited = set()
        def dfs(i):
            if i >= len(nums) or i in visited:
                return 0
            visited.add(i)
            cur = max(dfs(i+1), nums[i] + dfs(i+2))
            visited.remove(i)
            return cur
        return dfs(0)
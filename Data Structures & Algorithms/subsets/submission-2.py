class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        self.ss = []

        def dfs(i):
            if i == len(nums):
                res.append(self.ss.copy())
                return
            self.ss.append(nums[i])
            dfs(i+1)
            self.ss.pop()
            dfs(i+1)
        dfs(0)
        return res
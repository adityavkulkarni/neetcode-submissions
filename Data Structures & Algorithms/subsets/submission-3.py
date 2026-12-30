class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(i, ss):
            if i == len(nums):
                res.append(ss.copy())
                return
            ss.append(nums[i])
            dfs(i+1, ss)
            ss.remove(nums[i])
            dfs(i+1, ss)
            
        dfs(0, [])
        return res
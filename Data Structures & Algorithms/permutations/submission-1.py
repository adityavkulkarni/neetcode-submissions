class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)

        def dfs(cur, picked):
            if len(cur) == n:
                res.append(cur.copy())
                return
            
            for i in range(n):
                if not picked[i]:
                    picked[i] = True
                    cur.append(nums[i])
                    dfs(cur, picked)
                    picked[i] = False
                    cur.pop()
                    # dfs(cur, picked)
        
        dfs([], [False]* len(nums))
        return res
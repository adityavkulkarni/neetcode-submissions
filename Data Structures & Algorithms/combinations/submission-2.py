class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        nums = range(1, n+1)
        res = []
        
        def dfs(i, cur):
            if len(cur) == k:
                res.append(cur.copy())
                return
            if i >= n:
                return

            for j in range(i, n):
                cur.append(nums[j])
                dfs(j+1, cur)
                cur.pop()

        dfs(0, [])
        return res
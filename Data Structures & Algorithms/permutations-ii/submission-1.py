class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        cnt = {i: 0 for i in nums}
        for n in nums:
            cnt[n] += 1
        n = len(nums)
        def dfs(cur):
            if len(cur) == n:
                res.append(cur.copy())
                return
            
            for i in cnt:
                if cnt[i]:
                    cur.append(i)
                    cnt[i] -= 1
                    dfs(cur)
                    cur.pop()
                    cnt[i] += 1

        dfs([])
        return res
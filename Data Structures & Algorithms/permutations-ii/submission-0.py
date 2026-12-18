class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        cnt = {i: 0 for i in nums}
        for n in nums:
            cnt[n] += 1

        def dfs(cur):
            if len(cur) == len(nums):
                res.append(cur.copy())
                return
            for n in cnt:
                if cnt[n]:
                    cur.append(n)
                    cnt[n] -= 1
                    dfs(cur)
                    cur.pop()
                    cnt[n] += 1
        dfs([])
        return res
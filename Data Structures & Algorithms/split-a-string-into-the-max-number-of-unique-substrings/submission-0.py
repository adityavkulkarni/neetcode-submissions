class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        visit = set()

        def dfs(i): 
            if i == len(s):
                return 0
            res = 0
            for j in range(i, len(s)):
                if s[i:j+1] in visit:
                    continue
                visit.add(s[i:j+1])
                res = max(res, 1+  dfs(j+1))
                visit.remove(s[i:j+1])
            return res
        return dfs(0)

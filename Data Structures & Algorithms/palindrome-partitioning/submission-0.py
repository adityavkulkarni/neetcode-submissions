class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def check(a):
            if len(a) == 1: return True
            n = len(a)
            for i in range(n):
                if a[i] != a[n-1-i]: 
                    return False
            return True
        
        res = []

        def dfs(i, cur):
            if i >= len(s):
                res.append(cur.copy())
            
            for j in range(i, len(s)):
                if check(s[i:j+1]):
                    cur.append(s[i:j+1])
                    dfs(j+1, cur)
                    cur.pop()
        dfs(0, [])
        return res
            

        
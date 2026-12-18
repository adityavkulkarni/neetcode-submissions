class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        
        ref = "abc"
        res = []

        def dfs(cur, used):
            if len(cur) == n:
                res.append("".join(cur))
                return
            if len(cur) > n:
                return
            for i in range(len(ref)):
                if not used[i]:
                    cur.append(ref[i])
                    used[i] = True
                    dfs(cur, used)
                    cur.pop()
                    used[i] = False
        dfs([], [False for _ in ref])
        print(res)
        if k > len(res):
            return ""
        return res[k-1]
class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        
        ref = "abc"
        res = []

        def dfs(cur):
            if len(cur) == n:
                res.append("".join(cur))
                return
            if len(cur) > n:
                return
            for i in range(len(ref)):
                if len(cur) == 0 or cur[-1] != ref[i]:
                    cur.append(ref[i])
                    dfs(cur)
                    cur.pop()


        dfs([])
        print(res)
        if k > len(res):
            return ""
        return res[k-1]
class Solution:
    def smallestNumber(self, pattern: str) -> str:
        res = []

        def dfs(i, ans):
            if len(ans) == len(pattern) + 1:
                res.append("".join([str(a) for a in ans]))
                return

            if len(ans):
                if pattern[i-1] == "I":
                    for j in range(ans[-1]+1, 10):
                        if j not in ans:
                            ans.append(j)
                            dfs(i+1, ans)
                            ans.pop()
                elif pattern[i-1] == "D":
                    for j in range(1, ans[-1]):
                        if j not in ans: 
                            ans.append(j)
                            dfs(i+1, ans)
                            ans.pop()
            else:
                for j in range(1, 10):
                    ans.append(j)
                    dfs(i+1, ans)
                    ans.pop()

        

        dfs(0, [])
        return res[0]

class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        if len(s) > 12: return []
        res = []
        def dfs(i, dots, cur):
            if dots == 4 and i == len(s):
                res.append(cur[:-1])

            if dots > 4: 
                return

            for j in range(i, min(i+3, len(s))):
                if i != j and s[i] == "0": #trailing 0
                    continue
                if int(s[i:j+1]) < 256:
                    dfs(j+1, dots+1, cur + s[i:j+1] + ".")


        dfs(0, 0, "")
        return res
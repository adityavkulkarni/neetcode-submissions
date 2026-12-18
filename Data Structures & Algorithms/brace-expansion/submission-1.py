class Solution:
    def expand(self, s: str) -> List[str]:
        if '{' not in s: return [s]
        res = []

        def dfs(i, cur):
            if i == len(s):
                res.append(cur[::])
                return 
            
            if s[i] == '{':
                chars = ''
                j = i + 1
                while s[j] != '}':
                    if s[j] != ',':
                        chars += s[j]
                    j += 1
                for c in chars:
                    dfs(j+1, cur + c)
            else:
                dfs(i+1, cur + s[i])
        dfs(0, '')
        return res
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(cur, open, close):
            if open == close == n:
                res.append("".join(cur))
                return

            if open > close:
                cur.append(")")
                dfs(cur, open, close+1)
                cur.pop()
            if open < n:
                cur.append("(")
                dfs(cur, open+1, close)
                cur.pop()
            
        dfs([], 0, 0)
        return res
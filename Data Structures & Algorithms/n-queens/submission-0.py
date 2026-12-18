class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [["." for _ in range(n)] for _ in range(n)]
        row = set()
        col = set()
        d1 = set()
        d2 = set()
        res = []
        def dfs(r):
            if r == n:
                res.append(
                    ["".join(r) for r in board]
                )
                return True
            for c in range(n):
                if (c) in col or (r-c) in d1 or (r+c) in d2:
                    continue
                
                board[r][c] = "Q"
                row.add(r)
                col.add(c)
                d1.add(r-c)
                d2.add(r+c)

                dfs(r+1)
                board[r][c] = "."
                row.remove(r)
                col.remove(c)
                d1.remove(r-c)
                d2.remove(r+c)
        dfs(0)
        return res
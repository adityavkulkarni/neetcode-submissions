class Solution:
    def totalNQueens(self, n: int) -> int:
        res = 0
        # board = [["." for _ in range(n)] for _ in range(n)]

        col = set()
        d1 = set()
        d2 = set()

        def dfs(r):
            nonlocal res
            if r == n:
                res += 1
                return 
            
            for c in range(n):
                if c in col or (r-c) in d1 or (r+c) in d2:
                    continue
                
                col.add(c)
                d1.add(r-c)
                d2.add(r+c)

                dfs(r+1)

                col.remove(c)
                d1.remove(r-c)
                d2.remove(r+c)



        dfs(0)
        return res
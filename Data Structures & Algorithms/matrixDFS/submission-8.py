class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        R = len(grid)
        C = len(grid[0])

        def dfs(r, c):
            if r < 0 or r == R or c < 0 or c == C:
                return 0
            if grid[r][c] == 1:
                return 0
            
            if r == R-1 and c == C-1:
                return 1
            
            grid[r][c] = 1
            cnt = (
                dfs(r+1, c) +
                dfs(r-1, c) + 
                dfs(r, c+1) +
                dfs(r, c-1)
            )
            grid[r][c] =0
            return cnt
        
        return dfs(0, 0)
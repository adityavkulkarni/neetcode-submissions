class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        R = len(grid)
        C = len(grid[0])
        cnt = 0

        def dfs(r, c):
            if grid[r][c] == "0":
                return
            
            grid[r][c] = "0"
            
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr = r + dr
                nc = c + dc
                if nr < 0 or nr == R or nc < 0 or nc == C:
                    continue
                dfs(nr, nc)
    
        for i in range(R):
            for j in range(C):
                if grid[i][j] == "1":
                    dfs(i, j)
                    cnt += 1
        return cnt
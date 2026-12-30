class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        R = len(grid)
        C = len(grid[0])
        cnt = 0

        def dfs(r, c):
            if r < 0 or c < 0 or r >= R or c >= C:
                return 
            if grid[r][c] == "0":
                return 
            
            grid[r][c] = "0"
            dfs(r+1, c) 
            dfs(r-1, c)  
            dfs(r, c+1) 
            dfs(r, c-1)
            
        for i in range(R):
            for j in range(C):
                if grid[i][j] == "1":
                    dfs(i, j)
                    cnt += 1
        return cnt
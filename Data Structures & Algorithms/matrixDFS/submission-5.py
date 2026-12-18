class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        visited = set()
        memo = [[0 for j in range(len(grid[1]))] for _ in range(len(grid))]
        # memo[len(grid) - 1][len(grid[0]) - 1] = 1
        def dfs(r, c):
            if (r < 0 or c < 0 or r == len(grid) or c == len(grid[0])  or grid[r][c] == 1 or (r, c) in visited):
                return 0  # Out of bounds/ blocked/ visited
            if r == len(grid) - 1 and c == len(grid[0]) - 1:
                memo[r][c] = 1
                return memo[r][c]  # Valid
            if memo[r][c] > 0:
                return memo[r][c]
            visited.add((r, c))
            memo[r][c] = (
                    dfs(r - 1, c) +
                    dfs(r + 1, c) +
                    dfs(r, c - 1) +
                    dfs(r, c + 1)
            )
            visited.remove((r, c))  # Free for other paths
            return memo[r][c]

        return dfs(0, 0)
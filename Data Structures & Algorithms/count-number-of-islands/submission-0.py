class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        i = 0
        visited = set()

        def dfs(r, c):
            if (
                    r < 0 or c < 0 or r == len(grid) or c == len(grid[0])
                    or grid[r][c] == '0'
                    or (r, c) in visited
            ):
                return 0  # Out of bounds/ blocked/ visited
            count = 0
            if grid[r][c] == '1':
                visited.add((r, c))
                dfs(r - 1, c)
                dfs(r + 1, c)
                dfs(r, c - 1)
                dfs(r, c + 1)
                count = 1
                visited.remove((r, c))  # Free for other paths
            grid[r][c] = '0'
            return count

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                    i += dfs(r, c)
        return i
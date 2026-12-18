class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        area = 0
        visited = set()
        def dfs(r, c):
            if (
                    r < 0 or c < 0 or r == len(grid) or c == len(grid[0])
                    or grid[r][c] == '0'
                    or (r, c) in visited
            ):
                return 0  # Out of bounds/ blocked/ visited
            area = 0
            if grid[r][c] == '1':
                visited.add((r, c))
                area = 1
                area += dfs(r - 1, c)
                area += dfs(r + 1, c)
                area += dfs(r, c - 1)
                area += dfs(r, c + 1)
                visited.remove((r, c))  # Free for other paths
            grid[r][c] = '0'
            return area

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                    area = max(dfs(r, c), area)
        return area
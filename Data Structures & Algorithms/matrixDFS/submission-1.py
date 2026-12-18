

class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        visited = set()
        def dfs(r, c):
            if (r < 0 or c < 0 or r == len(grid) or c == len(grid[0])  or grid[r][c] == 1 or (r, c) in visited):
                return 0  # Out of bounds/ blocked/ visited
            if r == len(grid) - 1 and c == len(grid[0]) - 1:
                return 1  # Valid
            visited.add((r, c))
            count = (
                    dfs(grid, r - 1, c, visited) +
                    dfs(grid, r + 1, c, visited) +
                    dfs(grid, r, c - 1, visited) +
                    dfs(grid, r, c + 1, visited)
            )
            visited.remove((r, c))  # Free for other paths
            return count

        return dfs(0, 0)
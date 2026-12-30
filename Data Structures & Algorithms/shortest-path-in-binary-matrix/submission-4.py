class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        Q = deque()
        R = len(grid)
        C = len(grid[0])

        sp = 0
        Q.append((0, 0))
        # grid[0][0] = 1
        
        while Q:
            for _ in range(len(Q)):
                r, c = Q.popleft()
                if r < 0 or r == R or c < 0 or c == C:
                    continue
                if grid[r][c] == 1:
                    continue
                if r == R-1 and c == C-1:
                    return sp + 1
                grid[r][c] = 1
                for dr, dc in [
                    (0, 1), (0, -1),
                    (1, 0), (-1, 0),
                    (1, 1), (-1, -1),
                    (-1, 1), (1, -1)
                ]:
                    Q.append(((r+dr), (c+dc)))

            sp += 1

        return -1
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        R = len(grid)
        C = len(grid[0])

        Q = deque()
        minutes = 0
        fresh = 0
        
        for r in range(R):
            for c in range(C):
                if grid[r][c] == 2:
                    Q.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        while Q and fresh:
            for _ in range(len(Q)):
                rr, rc = Q.popleft()

                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nr = dr + rr
                    nc = dc + rc
                    if 0 <= nr < R and 0 <= nc < C:
                        if grid[nr][nc] == 1:
                            grid[nr][nc] = 2
                            Q.append((nr, nc))
                            fresh -= 1
            minutes += 1
        return minutes if fresh == 0 else -1


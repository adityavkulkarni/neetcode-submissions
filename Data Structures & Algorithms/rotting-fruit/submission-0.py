class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        R = len(grid)
        C = len(grid[0])

        Q = deque()

        minutes = 0
        fresh = 0
        for i in range(R):
            for j in range(C):
                if grid[i][j] == 2:
                    Q.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1

        while Q and fresh:
            for _ in range(len(Q)):
                r, c = Q.popleft()
                
                for nr, nc in [
                    (r+1, c), (r-1, c),
                    (r, c+1), (r, c-1)
                ]:
                    if (
                        nr >= 0 and nr < R and
                        nc >= 0 and nc < C and
                        grid[nr][nc] == 1
                    ):
                        grid[nr][nc] = 2
                        Q.append((nr, nc))
                        fresh -= 1
            minutes += 1
        return minutes if fresh == 0 else -1


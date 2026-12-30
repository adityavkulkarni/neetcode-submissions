class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        R = len(grid)
        C = len(grid[0])
        # seen = set()
        Q = deque()
        sp = 0

        Q.append((0, 0))

        while Q:
            for _ in range(len(Q)):
                r, c = Q.popleft()
                # if (r, c) in seen:
                #    continue
                if r < 0 or r == R or c < 0 or c == C:
                    continue
                if grid[r][c] == 1:
                    continue
                if r == R-1 and c == C-1:
                    return sp
                # seen.add((r, c))
                grid[r][c] = 1
                Q.append((r+1, c))
                Q.append((r-1, c))
                Q.append((r, c+1))
                Q.append((r, c-1))
                
            sp += 1
        return -1

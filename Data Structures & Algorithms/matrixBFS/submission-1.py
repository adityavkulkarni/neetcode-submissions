class Solution:
    def get_adj(self, r, c):
        return [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]

    def shortestPath(self, grid: List[List[int]]) -> int:
        length = 0
        visited = set()
        queue = []

        visited.add((0, 0))
        queue.append([(0, 0)])

        while queue:
            level = queue.pop(0)
            l = []
            for r, c in level:
                if r == len(grid) - 1 or c == len(grid[1]) - 1:
                    return length

                for dr, dc in self.get_adj(r, c):
                    if (
                            dr >= 0 and dc >= 0 and dr < len(grid) and dc < len(grid[0])
                            and (dr, dc) not in visited
                            and grid[dr][dc] == 0
                    ):
                        visited.add((dr, dc))
                        l.append((dr, dc))
                        length += 1
            if l:
                queue.append(l)
        return length
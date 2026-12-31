class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        R = len(grid)
        C = len(grid)

        heap = [(grid[0][0], 0, 0)]
        visited = set([(0, 0)])

        while heap:
            ht, r, c = heapq.heappop(heap)
            if r == R-1 and c == C-1:
                return ht
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr = r + dr
                nc = c + dc
                if 0 <= nc < C and 0 <= nr < R and (nr, nc) not in visited:
                    visited.add((nr, nc)) 
                    heapq.heappush(heap, (max(grid[nr][nc], ht), nr, nc))
        # print(visited)
        # return max(visited, key=lambda x: x[2])[2]
        return -1
        
        '''def dfs(r, c, t, visited):
            if r == R - 1 and c == C - 1:
                return True
            visited.add((r, c))
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < R and 0 <= nc < C and (nr, nc) not in visited and grid[nr][nc] <= t:
                    if dfs(nr, nc, t, visited):
                        return True
            return False

        low = grid[0][0]
        high = R * C - 1
        ans = high
        while low <= high:
            mid = (low + high) // 2
            if grid[0][0] <= mid and dfs(0, 0, mid, set()):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return ans'''
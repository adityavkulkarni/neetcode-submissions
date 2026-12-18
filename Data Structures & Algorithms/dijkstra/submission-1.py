class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {i: [] for i in range(0, n)}
        for s, d, w in edges:
            adj[s].append((d, w))

        res = {i: -1 for i in range(0, n)}
        heap = [(0, src)]

        while heap:
            c_d, c_n = heapq.heappop(heap)
            if res[c_n] == -1:
                res[c_n] = c_d
                for neighbor, d in adj[c_n]:
                    if res[neighbor] == -1:
                        heapq.heappush(heap, (d + c_d, neighbor))
        return res
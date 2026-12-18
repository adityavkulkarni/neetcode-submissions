class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {i: [] for i in range(0, n)}
        for s, d, w in edges:
            adj[s].append((d, w))

        res = {}
        heap = [(0, src)]

        while heap:
            c_d, c_n = heapq.heappop(heap)
            if c_n not in res:
                res[c_n] = c_d
                for neighbor, d in adj[c_n]:
                    if neighbor not in res:
                        heapq.heappush(heap, (d + c_d, neighbor))
        return res
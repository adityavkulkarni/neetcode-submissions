class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {i: [] for i in range(n)}

        for edge in edges:
            adj[edge[0]].append((edge[1], edge[2]))
        # print(adj)

        min_heap = []
        shortest = {i: -1 for i in range(n)}
        visited = set()

        heapq.heappush(min_heap, [0, src])
        while min_heap:

            w, cur = heapq.heappop(min_heap)
            if cur in visited:
                continue
            visited.add(cur)
            shortest[cur] = min(w, shortest[cur]) if shortest[cur] > -1 else w
            for n, wn in adj[cur]:
                    heapq.heappush(min_heap, [w+wn, n])
        
        return shortest

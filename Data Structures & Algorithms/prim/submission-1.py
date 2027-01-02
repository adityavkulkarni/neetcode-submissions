class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = {i: [] for i in range(n)}
        for e in edges:
            adj[e[0]].append((e[1], e[2]))
            adj[e[1]].append((e[0], e[2]))
        
        visited = set()
        # print(adj)
        visited.add(0)
        heap = [(i[1], i[0]) for i in adj[0]]
        heapq.heapify(heap)
        prev = 0
        res = []
        ans = 0
        while heap and len(visited) < n:
            wt, cur = heapq.heappop(heap)
            if cur in visited:
                continue
            ans += wt
            visited.add(cur)
            res.append([prev, cur, wt])
            for nb, w in adj[cur]:
                heapq.heappush(heap, (w, nb))
            prev = cur
        print(res)
        return ans if len(visited) == n else -1

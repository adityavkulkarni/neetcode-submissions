class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def dist(p1, p2):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
        
        adj = {f"p{i}": [] for i in range(len(points))}

        for i in range(len(points)):
            for j in range(len(points)):
                if i != j:
                    adj[f"p{i}"].append([f"p{j}", dist(points[i], points[j])])
        # print(adj)
        heap = [[e[1], e[0]] for e in adj["p0"]]
        heapq.heapify(heap)
        visited = set()
        visited.add("p0")
        cost = 0
        while heap and len(visited) < len(points):
            # print(visited)
            wt, cur = heapq.heappop(heap)
            if cur in visited:
                continue
            visited.add(cur)
            cost += wt
            for n in adj[cur]:
                heapq.heappush(heap, [n[1], n[0]])
        return cost

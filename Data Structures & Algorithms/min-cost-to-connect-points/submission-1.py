class UF:
    def __init__(self, n):
        self.parent = {i: i for i in range(n)}
        self.rank = {i: 0 for i in range(n)}

    def find(self, n):
        cur = n 
        while self.parent[cur] != cur:
            self.parent[cur] = self.parent[self.parent[cur]]
            cur = self.parent[cur]
        return cur
    
    def union(self, a, b):
        ar = self.find(a)
        br = self.find(b)

        if ar == br: 
            return False
        
        if self.rank[ar] == self.rank[br]:
            self.parent[br] = ar
            self.rank[ar] += 1
        elif self.rank[ar] < self.rank[br]:
            self.parent[ar] = br
        else:
            self.parent[br] = ar
        return True

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def dist(p1, p2):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
        
        # Kruskals
        heap = []
        for i in range(len(points)):
            for j in range(len(points)):
                if i != j:
                    heapq.heappush(heap, [dist(points[i], points[j]), (i, j)])

        msp = []
        cost = 0
        uf = UF(len(points))
        while heap and len(msp) < len(points)-1:
            wt, e = heapq.heappop(heap)
            if not uf.union(e[0], e[1]):
                continue
            msp.append([e, wt])
            cost += wt
        return cost




        # Prims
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

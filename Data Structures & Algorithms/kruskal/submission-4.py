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
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        heap = []
        uf = UF(n)
        for e in edges:
            heapq.heappush(heap, [e[2], (e[0], e[1])])
        # print(heap)
        msp = []
        cost = 0

        while heap and len(msp) < n - 1:
            wt, e = heapq.heappop(heap)
            if not uf.union(e[0], e[1]):
                continue
            msp.append([e, wt])
            cost += wt
        return cost if len(msp) == n - 1 else -1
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

def get_mst(n: int, edges: List[List[int]], include=-1) -> int:
        heap = []
        uf = UF(n)
        for e in edges:
            heapq.heappush(heap, [e[2], (e[0], e[1])])
        # heapq.heapify(heap)
        heap.sort(key=lambda x: x[0])
        # print(heap)

        msp = []
        cost = 0
        if include > -1:
            cost += edges[include][2]
            uf.union(edges[include][0], edges[include][1])
            msp.append(set([edges[include][0], edges[include][1]]))

        while heap and len(msp) < n - 1:
            wt, e = heapq.heappop(heap)
            if not uf.union(e[0], e[1]):
                continue
            msp.append(set(e))
            cost += wt
        return cost if len(msp) == n - 1 else -1, msp


class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:

        base_mst, _ = get_mst(n, edges)

        critical_edges = []
        p_critical_edges = []
        
        for i in range(len(edges)):
            if i == len(edges):
                return
            
            if i == len(edges) - 1:
                c_mst, mst = get_mst(n, edges[: i])
            else:
                c_mst, mst = get_mst(n, edges[: i] + edges[i+1: ])
            # created += 1
            if c_mst == -1 or c_mst > base_mst:
                critical_edges.append(i)
            else:
                # print(f"ps")
                c_mst, mst = get_mst(n, edges, include=i)
                # print()
                if base_mst == c_mst:
                    p_critical_edges.append(i)
        return [critical_edges, p_critical_edges]



        
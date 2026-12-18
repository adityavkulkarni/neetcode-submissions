class UnionFind:
    def __init__(self, n: int):
        self.par = dict()
        self.rank = dict()
        for i in range(1, n+1):
            self.par[i] = i
            self.rank[i] = 0

    def find(self, x: int) -> int:
        p = self.par[x]
        while self.par[p] != p:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        return p


    def union(self, x: int, y: int) -> bool:
        if self.par[x] == self.par[y]:
            return False
        p1 = self.find(x)
        p2 = self.find(y)

        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
        elif self.rank[p1] < self.rank[p2]:
            self.par[p1] = p2
        else:
            self.par[p2] = p1
            self.rank[p1] += 1
        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = UnionFind(len(edges))
        last_edge = None
        for edge in edges:
            if not uf.union(edge[0], edge[1]):
                last_edge = edge
        return last_edge
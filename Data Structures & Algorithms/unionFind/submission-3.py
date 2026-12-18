class UnionFind:

    def __init__(self, n: int):
        self.par = dict()
        self.rank = dict()
        for i in range(n):
            self.par[i] = i
            self.rank[i] = 0

    def find(self, x: int) -> int:
        p = self.par[x]
        while self.par[p] != p:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        return p

    def isSameComponent(self, x: int, y: int) -> bool:
        if self.find(x) == self.find(y):
            return True
        return False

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

    def getNumComponents(self) -> int:
        components = set()
        for i in self.par:
            components.add(self.find(i))
        return len(components)
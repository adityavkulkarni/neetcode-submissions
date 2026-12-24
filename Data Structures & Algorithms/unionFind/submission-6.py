class UnionFind:
    
    def __init__(self, n: int):
        self.rank = {k: 0 for k in range(n)}
        self.parent = {k: k for k in range(n)}

    def find(self, x: int) -> int:
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def union(self, x: int, y: int) -> bool:
        xr = self.find(x)
        yr = self.find(y)
        
        if xr == yr:
            return False
        
        if self.rank[xr] == self.rank[yr]:
            self.parent[yr] = xr
            self.rank[xr] += 1
        elif self.rank[xr] > self.rank[yr]:
            self.parent[yr] = xr
        else:
            self.parent[xr] = yr
        return True

    def getNumComponents(self) -> int:
        return len(set(self.find(x) for x in self.parent))


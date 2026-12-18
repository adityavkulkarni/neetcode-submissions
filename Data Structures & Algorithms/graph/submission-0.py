class Graph:
    def __init__(self):
        self.adj = {}

    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adj:
            self.adj[src] = set()
        if dst not in self.adj:
            self.adj[dst] = set()
        if src != dst:
            self.adj[src].add(dst)

    def removeEdge(self, src: int, dst: int) -> bool:
        if src in self.adj:
            if dst in self.adj[src]:
                self.adj[src].remove(dst)
                return True
        return False

    def hasPath(self, src: int, dst: int) -> bool:
        q = [src]
        visited = set([src])

        while q:
            for i in range(len(q)):
                cur = q.pop(0)
                if cur == dst:
                    return True
                for n in self.adj.get(cur, set()):
                    visited.add(n)
                    q.append(n)
        return False

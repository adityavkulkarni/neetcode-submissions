class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = {i: i for i in range(n)}
        rank = {i: 0 for i in range(n)}

        def find(x):
            p = parent.get(x)
            while parent[p] != p:
                parent[p] = parent[parent[p]]
                p = parent[p]
            return p
        
        def union(x, y):
            x_p = find(x)
            y_p = find (y)
            if x_p == y_p:
                return
            if rank[x_p] == rank[y_p]:
                parent[x_p] = y_p
                rank[y_p] += 1
            elif rank[x_p] < rank[y_p]:
                parent[x_p] = y_p
            else:
                parent[y_p] = x_p

        for edge in edges:
            union(edge[0], edge[1])

        cnt = 0
        for p in parent:
            if parent[p] == p: 
                cnt += 1
        return cnt



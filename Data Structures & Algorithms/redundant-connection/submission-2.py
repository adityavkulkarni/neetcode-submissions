class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        parent = {}
        rank = {}

        def find(x):
            if x not in parent:
                parent[x] = x
                rank[x] = 0
            
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        def union(x, y):
            xr = find(x)
            yr = find(y)

            if xr == yr:
                return False
            
            if rank[xr] == rank[yr]:
                parent[xr] = yr
                rank[yr] += 1
            elif rank[xr] > rank[yr]:
                parent[yr] = xr
            else:
                parent[xr] = yr
            return True
        
        for edge in edges:
            if not union(edge[0], edge[1]):
                return edge
            
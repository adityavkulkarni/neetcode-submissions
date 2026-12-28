class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent = {}
        rank = {}
        def find(x):
            if x not in parent:
                parent[x] = x
                rank[x] = 1
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(x, y):
            xr = find(x)
            yr = find(y)

            parent[xr] = yr
            if xr == yr:
                return False
            if rank[xr] > rank[yr]:
                parent[yr] = xr
            elif rank[yr] > rank[xr]:
                parent[xr] = yr
            else:
                parent[yr] = xr
                rank[xr] += 1
            return True

        components = []
        email_to_name = {}
        for acc in accounts:
            cur = []
            for acc_2 in acc[1:]:
                cur.append([acc[1], acc_2, acc[0]])
                email_to_name[acc_2] = acc[0]
            components.append(cur)
        # print(components)
        for comp in components:
            # if comp[0] in parents or comp[1] in parents:
            for edge in comp:
                union(edge[0], edge[1])
        print(parent)
        # print(email_to_name)
        
        parent_map = {}
        for p in parent:
            f_p = find(p)
            if f_p not in parent_map:
                parent_map[f_p] = []
            parent_map[f_p].append(p)
        print(parent_map)
        res = []
        for p in parent_map:
            res.append([email_to_name[p]] + sorted(parent_map[p]))
        return res

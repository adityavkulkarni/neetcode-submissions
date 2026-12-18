class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        def find(x):
            p = par[x]
            while par[p[0]][0] != p[0]:
                par[p[0]] = par[par[p[0]][0]]
                p = par[p[0]]
            return p

        def union(x, y):
            p1 = find(x)
            p2 = find(y)

            if p1[0] == p2[0]:
                return False

            if rank[p1[0]] > rank[p2[0]]:
                par[p2[0]] = p1
            elif rank[p1[0]] < rank[p2[0]]:
                par[p1[0]] = p2
            else:
                par[p2[0]] = p1
                rank[p1[0]] += 1
            return True
        par = dict()
        rank = dict()
        for account in accounts:
            name = account[0]
            for email in account[1:]:
                par[email] = (email, name)
                rank[email] = 0
        for account in accounts:
            name = account[0]
            for i in range(1, len(account)-1):
                union(account[i], account[i+1])
        res = {}
        for k in par:
            v = find(k)
            if v in res:
                res[v].append(k)
            else:
                res[v] = [k]
        results = []
        for k in res:
            results.append([k[1]] + res[k])
        return results
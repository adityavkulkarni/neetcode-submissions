class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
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
                return xr
            if rank[xr] > rank[yr]:
                parent[yr] = xr
                return xr
            elif rank[yr] > rank[xr]:
                parent[xr] = yr
                return yr
            else:
                parent[yr] = xr
                rank[xr] += 1
                return xr

        email_to_ind = {}
        ind_to_name = {}
        for i, acc in enumerate(accounts):
            ind_to_name[i] = acc[0]
            for email in acc[1:]:
                if email in email_to_ind:
                    email_to_ind[email] = union(i, email_to_ind[email])
                else:
                    email_to_ind[email] = find(i)
        
        ind_to_email = {}
        for email in email_to_ind:
            ind = find(email_to_ind[email])
            if ind not in ind_to_email:
                ind_to_email[ind] = []
            ind_to_email[ind].append(email)
        print(ind_to_email)
        print(ind_to_name)
        res = []
        for ind in ind_to_email:
            res.append([ind_to_name[ind]] + sorted(ind_to_email[ind]))

        return res

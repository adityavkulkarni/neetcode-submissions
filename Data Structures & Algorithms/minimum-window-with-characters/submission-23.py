class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t): return ""
        have = 0
        td = Counter(t)
        h = {}
        need = len(td)
        l = 0 
        r = 0
        n = len(s)
        res = float('inf')
        minres = [0, 100,000]
        while r < n:
            h[s[r]] = h.get(s[r], 0) + 1
            if h[s[r]] == td.get(s[r], -1):
                have += 1
            # print(f"h: {h} \n td: {td}")
            # print(f"have: {have} need: {need}")
            while have == need:
                if res > (r-l+1):
                    minres = [l, r+1]
                    res = r-l+1
                    # print(f"res = {s[minres[0]:minres[1]]}")
                h[s[l]] -= 1
                if s[l] in td and h[s[l]] < td[s[l]]:
                    have -= 1
                l += 1
            r += 1
        
        return s[minres[0]:minres[1]] if res < float('inf') else ""


        """if len(s) < len(t): return ""
        t_cnt = Counter(t)
        r = 0
        l = 0
        res = []

        def check(b, m):
            # print(f"b={b} m={m}")
            for c in m:
                if c not in b or b[c] < m[c]:
                    # print("F")
                    return False
            # print("T")
            return True
        res = []
        minres = ""
        f = {}
        while l <= r and r < len(s):
            f[s[r]] = f.get(s[r], 0) + 1
            # print(s[l:r+1])
            # print(check(f, t_cnt))
            res.append(s[r])
            while check(f, t_cnt):

                if minres == "" or ( minres != "" and len(res) < len(minres)):
                    # print(f"res: {res}, minres: {minres}")
                    minres = "".join(res)
                f[s[l]] -= 1
                l += 1
                res.pop(0)
                
                #print(res)
                # print(f"m: {minres}")
            r += 1            
        return minres"""

        
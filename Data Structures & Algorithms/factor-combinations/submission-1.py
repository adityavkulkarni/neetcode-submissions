class Solution:
    def getFactors(self, n: int) -> List[List[int]]:
        res = []

        def dfs(factors):
            if len(factors) > 1:
                res.append(factors.copy())
            
            last = factors.pop()
            i = 2 if not factors else factors[-1]

            while i <= last // i and i <= n//2:
                if last % i == 0:
                    factors.append(i)
                    factors.append(last // i)
                    dfs(factors)
                    factors.pop()
                    factors.pop()
                i += 1
            factors.append(last)
        dfs([n])
        return res
class Solution:
    def findStrobogrammatic(self, n: int) -> List[str]:
        pairs = [
            ['0', '0'], ['1', '1'], ['8', '8'],
            ['6', '9'], ['9', '6']
        ]
        res = []
        def dfs(i):
            if i == 0:
                return [""]
            if i == 1:
                return ["0", "1", "8"]
            prev = dfs(i-2)

            cur = []

            for p in prev:
                for pair in pairs:
                    if pair[0] != '0' or i != n:
                        cur.append(pair[0] + p + pair[1])
            return cur
        return dfs(n)
class Solution:
    def maxLength(self, arr: List[str]) -> int:
        res = 0

        def check(a, b):
            return len(set(a).union(set(b))) == len(a+b)

        def dfs(i, prev):
            nonlocal res
            if i == len(arr):
                return
            if check(prev, arr[i]):
                res = max(res, len(prev+arr[i]))
            for j in range(i, len(arr)):
                if j != i:
                    dfs(j, prev+arr[i])
                    dfs(j, prev)

            
        dfs(0,"")
        return res
class Solution:
    def maxLength(self, arr: List[str]) -> int:
        res = 0

        def check(a, b):
            return len(set(a).union(set(b))) == len(a+b)

        def dfs(i, prev):
            nonlocal res
            if check(prev, arr[i]):
                res = max(res, len(prev+arr[i]))
                prev += arr[i]
            if i == len(arr):
                return
            for j in range(i+1, len(arr)):
                if j != i:
                    dfs(j, prev)
            if check(prev, arr[i]):
                prev -= arr[i]
            
        dfs(0,"")
        return res
class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 1
        l = 0

        for r in range(1, len(arr)-1):
            if (
                (arr[r-1] >= arr[r] and arr[r] >= arr[r+1]) or 
                (arr[r-1] <= arr[r] and arr[r] <= arr[r+1])
            ):
                l = r-1
            if (arr[r-1] == arr[r] or arr[r] == arr[r+1]):
                l = r
            res = max(res, r-l+1)
        return res
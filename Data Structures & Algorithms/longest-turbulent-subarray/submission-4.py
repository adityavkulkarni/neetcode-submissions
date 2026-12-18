class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 1
        l = 0

        for r in range(1, len(arr)):
            if arr[r] == arr[r-1]:
                l = r
            elif r >= 2 and(
                (arr[r-1] >= arr[r] and arr[r-2] >= arr[r-1]) or 
                (arr[r-1] <= arr[r] and arr[r-2] <= arr[r-1])
            ):
                l = r - 1
            
            res = max(res, r-l+1)
        return res
class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l = 0
        r = 0
        avg = 0
        cnt = 0
        while r < len(arr):
            avg += arr[r]
            if r - l + 1 == k:
                if avg / k >= threshold:
                    cnt += 1
                avg -= arr[l]
                l += 1
            r+=1
        return cnt
class Solution:
    def avg(self, a):
        return sum(a) / len(a)
        
    def numOfSubarrays(self, arr, k: int, threshold: int) -> int:
        L = 0
        count = 0

        for R in range(L+k, len(arr)+1):
            if R - L > k:
                L += 1
            if R > len(arr):
                return count
            if self.avg(arr[L:R]) >= threshold:
                count += 1
        return count
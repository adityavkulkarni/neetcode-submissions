class Solution:
    def avg(self, a):
        return sum(a) / len(a)
        
    def numOfSubarrays(self, arr, k: int, threshold: int) -> int:
        L = 0
        count = 0

        for L in range(0, len(arr)-k+1):
            if self.avg(arr[L:L+k]) >= threshold:
                count += 1
        return count
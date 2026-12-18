class Solution:
    def numOfSubarrays(self, arr, k: int, threshold: int) -> int:
        L = 0
        count = 0
        sum = 0
        for R in range(0, len(arr)):
            sum += arr[R]
            if R - L == k and sum / k >= threshold:
                count += 1
                sum -= arr[L]
                L += 1
            if R - L + 1 > k:
                sum -= arr[L]
                L += 1
        return count

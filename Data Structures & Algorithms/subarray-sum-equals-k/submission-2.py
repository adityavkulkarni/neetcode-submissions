class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cur = 0
        res = 0
        prefixSums = {0: 1} # cnt of instances with prefix sums
        
        for n in nums:
            cur += n
            res += prefixSums.get(cur - k, 0)
            prefixSums[cur] = 1 + prefixSums.get(cur, 0)
                
        return res
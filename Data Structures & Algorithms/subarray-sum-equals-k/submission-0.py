class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        pre = {0: 1}
        cur = 0
        for n in nums:
            cur += n
            res += pre.get(cur-k, 0)
            pre[cur] = 1 + pre.get(cur, 0)
        return res
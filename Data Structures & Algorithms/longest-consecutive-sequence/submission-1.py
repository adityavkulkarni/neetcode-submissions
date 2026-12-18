class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        n_set = set(nums)
        for n in n_set:
            if n-1 not in n_set:
                i = 1
                while (n + i) in n_set:
                    i += 1
                res = max(i, res)
        return res
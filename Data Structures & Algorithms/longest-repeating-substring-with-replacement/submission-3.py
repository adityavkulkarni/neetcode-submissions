class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0

        for key in set(s):
            L = 0
            count = 0
            for R in range(len(s)):
                if s[R] == key:
                    count += 1
                while R-L+1 - count > k:
                    if s[L] in key:
                        count -= 1
                    L += 1
                res = max(res, R-L+1)
        return res
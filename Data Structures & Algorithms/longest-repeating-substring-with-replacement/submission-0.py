class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        distinct = 0
        res = 0
        mp = set()
        for R in range(len(s)):
            while len(mp) > k:
                res = max(R-L+1, res)
                mp.remove(s[L])
                L += 1
                distinct -= 1
            mp.add(s[R])
            distinct += 1
        return distinct
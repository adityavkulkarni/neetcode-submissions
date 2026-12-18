class Solution:
    def get_dict(self, s):
        d = dict()
        for c in s:
            if c in d:
                d[c] += 1
            else:
                d[c] = 1
        return d
    def get_max(self, d):
        if d:
            return sorted(d.keys(), key=lambda x: -d[x])[0]
        return 0
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        res = 0
        for R in range(len(s)):
            count = self.get_dict(s[L:R+1])
            m_key = self.get_max(count)
            while R-L+1 -  count[m_key] > k:
                if s[L] in count:
                    count[s[L]] -= 1
                L += 1
            res = max(res, R-L+1)
        return res
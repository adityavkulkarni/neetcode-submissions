class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_cnt = {}
        for c in s:
            s_cnt[c] = s_cnt.get(c, 0) + 1
        t_cnt ={}
        for c in t:
            t_cnt[c] = t_cnt.get(c, 0) + 1
            if c not in s_cnt:
                return False
        return s_cnt == t_cnt
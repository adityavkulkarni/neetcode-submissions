class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_cnt = {}
        for c in s:
            if c in s_cnt:
                s_cnt[c] += 1
            else:
                s_cnt[c] = 1
        t_cnt = {}
        for c in t:
            if c in t_cnt:
                t_cnt[c] += 1
            else:
                t_cnt[c] = 1
        t = list(t_cnt.keys())[:]
        for c in t:
            if c not in s_cnt:
                return False
            if t_cnt[c] != s_cnt[c]:
                return False
            else:
                t_cnt.pop(c)
                s_cnt.pop(c)
        return len(t_cnt) == len(s_cnt)
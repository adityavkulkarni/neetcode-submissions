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
        
        for c in t_cnt:
            if c not in s_cnt: 
                return False
            if t_cnt[c] != s_cnt[c]:
                return False
        return True
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        def f_cnt(s):
            cnt = [0] * 26
            for c in s:
                cnt[ord(c)-ord('a')] += 1
            return tuple(cnt)
        
        for s in strs:
            f = f_cnt(s)
            if f not in res:
                res[f] = []
            res[f].append(s)
        return [list(v) for v in res.values()]
        
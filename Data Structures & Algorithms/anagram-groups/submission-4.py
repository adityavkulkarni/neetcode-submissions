class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        
        def f_cnt(s):
            cnt = [0] * 26
            for c in s:
                cnt[ord(c) - ord('a')] += 1
            return tuple(cnt)
            
        for s in strs:
            freq = f_cnt(s)
            if freq not in res:
                res[freq] = []
            res[freq].append(s)
        
        return list(res.values())
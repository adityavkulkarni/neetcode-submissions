class Solution:
    def f_count(self, s):
        cnt = [0] * 26
        for c in s:
            cnt[ord(c) - 97] += 1
        return tuple(cnt)
    def s_count(self, s):
        return tuple(sorted(s))
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counter = {}
        for s in strs:
            cnt = self.s_count(s)
            if cnt in counter:
                counter[cnt].append(s)
            else:
                counter[cnt] = [s]
        return list(counter.values())

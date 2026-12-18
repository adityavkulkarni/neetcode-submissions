class Solution:
    def count(self, s):
        cnt = [0] * 26
        for c in s:
            cnt[ord(c) - 97] += 1
        return tuple(cnt)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counter = {}
        for s in strs:
            cnt = self.count(s)
            if cnt in counter:
                counter[cnt].append(s)
            else:
                counter[cnt] = [s]
        return list(counter.values())

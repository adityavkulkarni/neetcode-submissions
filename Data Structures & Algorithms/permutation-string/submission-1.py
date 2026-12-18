class Solution:
    def get_freq(self, s):
        freq = [0] * 26
        for c in s:
            freq[ord(c) - 97] += 1
        return freq
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_freq = self.get_freq(s1)
        n_s1 = len(s1)
        n_s2 = len(s2)
        l = 0
        while l + n_s1 <= n_s2:
            if self.get_freq(s2[l: l + n_s1]) == s1_freq:
                return True
            l += 1
        return False


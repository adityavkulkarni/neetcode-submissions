class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        res = 0
        visited = set()
        for R in range(0, len(s)):
            while s[R] in visited:
                visited.remove(s[L])
                L += 1
            visited.add(s[R])
            res = max(res, R - L + 1)
        return res
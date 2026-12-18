class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l = 0
        seen = set()

        for r in range(len(s)):
            if s[r] in seen:
                res = max(len(seen), res)
                seen.remove(s[l])
                l += 1
            seen.add(s[r])
        return max(res, len(seen))
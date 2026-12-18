class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        chars = {k: 0 for k in s}
        res = 0
        l = 0
        f = 0
        
        for r in range(len(s)):
            chars[s[r]] += 1

            f = max(f, chars[s[r]])
            # if (r-l+1) - max(chars.values()) > k:
            if (r-l+1) - f > k:
                chars[s[l]] -= 1
                l +=1

            res = max(res, r-l+1)
        return res
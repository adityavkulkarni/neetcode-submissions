class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += f"{len(s)}#{s}"
        return res
    def decode(self, s: str) -> List[str]:
        digits = "0123456789"
        i = 0
        n = len(s)
        res = [] # 4#aaaa
        while i < n:
            cnt = ""
            k = 0
            while s[i+k] in digits:
                cnt += s[i+k]
                k += 1
            i += k
            cnt = int(cnt)
            if i < n and s[i] == "#":
                res.append(s[i+1: i+1+cnt])
                i = i+1+int(cnt)
        return res
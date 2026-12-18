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
            if s[i] in digits and i+1 < n and s[i+1] == "#":
                res.append(s[i+2: i+2+int(s[i])])
                i = i+2+int(s[i])
        return res
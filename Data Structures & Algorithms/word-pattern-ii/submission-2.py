class Solution:
    def wordPatternMatch(self, pattern: str, s: str) -> bool:
        def dedup(s: str) -> str:
            seen = set()
            out = []
            for ch in s:
                if ch not in seen:
                    seen.add(ch)
                    out.append(ch)
            return "".join(out)

        pattern_set = dedup(pattern)
        pmap = {k: "" for  k in pattern_set}
        pmatch = {k: False for k in pattern_set}

        res = []
        s_cpy = s[::]

        def dfs():
            x = s
            for key in pmap:
                if len(pmap[key]):
                    x = s.replace(pmap[key], key) 
                    if x.count(key) == pattern.count(key):
                        pmatch[key] == True
            if x == pattern:
                return True

            
            idx = 0
            key = pattern_set[0]
            for key in pattern_set:
                # define new pattern-> word mappings
                if not pmatch[key] and idx + len(pmap[key]) +1 < len(s):
                    tmp = pmap[key]
                    pmap[key] = s[idx:idx+len(pmap[key])+1]
                    idx = idx + len(pmap[key])+1
                    if dfs(): 
                        return True
            return False
            
        return dfs()
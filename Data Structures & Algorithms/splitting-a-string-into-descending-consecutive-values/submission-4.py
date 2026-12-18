class Solution:
    def splitString(self, s: str) -> bool:
        def dfs(i, prev):
            if i == len(s):
                return True
            
            for j in range(i, len(s)):
                s1 = int(s[i:j+1])
                if prev-s1 == 1 and dfs(j+1, s1):
                    print(f"p: {prev} c: {s1}")
                    return True
            return False

        for i in range(len(s)-11):
            if dfs(i+1, int(s[:i+1])):
                return True
            

        return False
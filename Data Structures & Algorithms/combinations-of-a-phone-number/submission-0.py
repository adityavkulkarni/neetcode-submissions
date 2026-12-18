class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0: 
            return []
        m = {
            '2': "abc",
            '3': "def",
            '4': "ghi",
            '5': "jkl",
            '6': "mno",
            '7': "pqrs",
            '8': "tuv",
            '9': "wxyz"
        }

        res = []

        def dfs(i, cur):
            if len(cur) == len(digits):
                res.append("".join(cur))
                return
            if digits[i] not in m and i > len(digits):
                return
            for j in range(len(m[digits[i]])):
                cur.append(m[digits[i]][j])
                dfs(i+1, cur)
                cur.pop()
        dfs(0, [])
        return res
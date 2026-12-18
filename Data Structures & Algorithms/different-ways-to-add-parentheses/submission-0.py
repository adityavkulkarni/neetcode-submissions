class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        def dfs(l, r):
            if  "+" not in expression[l:r+1] and "-" not in expression[l:r+1] and "*" not in expression[l:r+1]:
                return [int(expression[l:r+1] )]
            res = []
            for i in range(l, r+1):
                if expression[i] in "+-*":
                    n1 = dfs(l, i-1)
                    n2 = dfs(i+1, r)

                    for i1 in n1:
                        for i2 in n2:
                            if expression[i] == "+":
                                res.append(i1 + i2)
                            elif expression[i] == "-":
                                res.append(i1 - i2)
                            elif expression[i] == "*":
                                res.append(i1 * i2)
            return res
        return dfs(0, len(expression)-1)


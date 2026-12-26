class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        res = [0] * n

        for i in range(n):
            last = None
            while stack and temperatures[i] > stack[-1][0]:
                last = stack.pop()
                res[last[1]] = i - last[1]
            stack.append((temperatures[i], i))
        return res
        
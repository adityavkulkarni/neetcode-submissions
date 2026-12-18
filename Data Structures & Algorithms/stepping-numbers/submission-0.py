class Solution:
    def countSteppingNumbers(self, low: int, high: int) -> List[int]:
        nums = list(range(low, high + 1))
        res = []

        def dfs(cur):
            if len(cur) == 1:
                return True
            print(f"{cur}")

            if abs(cur[0]-cur[1]) == 1:
                return dfs(cur[1:])
            return False

        for n in nums:
            if dfs([int(digit) for digit in str(n)]):
                res.append(n)
        return res
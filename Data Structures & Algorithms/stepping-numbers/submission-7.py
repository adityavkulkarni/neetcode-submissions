class Solution:
    def countSteppingNumbers(self, low: int, high: int) -> List[int]:
        # nums = list(range(low, high + 1))
        res = []
        visit = dict()
        def dfs(cur):
            if len(cur) == 1:
                if tuple(cur) not in visit:
                    visit[tuple(cur)] = True
                return True

            if abs(cur[0]-cur[1]) == 1:
                if tuple(cur[1:]) in visit:
                    return visit[tuple(cur[1:])]
                else:
                    return dfs(cur[1:])
            if tuple(cur) not in visit:
                visit[tuple(cur)] = False
            return False

        for n in range(low, high + 1):
            if dfs([int(digit) for digit in str(n)]):
                res.append(n)
        return res
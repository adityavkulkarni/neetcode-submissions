class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        # return self.canPartitionKSubsets(matchsticks, 4)
        target = sum(matchsticks) / 4
        if int(target)  != target: return False 

        sides = [0] * 4
        matchsticks.sort(reverse=True)
        def dfs(i):
            if i == len(matchsticks):
                return True

            for side in range(4):
                if sides[side] + matchsticks[i] <= target:
                    sides[side] += matchsticks[i]
                    if dfs(i+1):
                        return True
                    sides[side] -= matchsticks[i]
                if sides[side] == 0:
                    break
            return False
        return dfs(0)
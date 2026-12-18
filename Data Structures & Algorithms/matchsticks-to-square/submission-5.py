class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        target = sum(nums) 
        if target % k: return False
        target = target / k
        nums.sort(reverse=True)
        if nums[0] > target: return False
        ss = [0] * k

        def dfs(i):
            if i == len(nums):
                return True

            for j in range(k):
                if ss[j] + nums[i] <= target:
                    ss[j] += nums[i]
                    if dfs(i+1):
                        return True
                    ss[j] -= nums[i]
                    if ss[j] == 0:
                        break
            return False
        return dfs(0)    
    def makesquare(self, matchsticks: List[int]) -> bool:
        return self.canPartitionKSubsets(matchsticks, 4)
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
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(i, ss, total):
            if i >= len(nums) or total > target:
                return
            if total == target:
                res.append(ss.copy())
                return

            ss.append(nums[i])
            dfs(i, ss, total+nums[i])
            ss.pop()
            dfs(i+1, ss, total)

        dfs(0, [], 0)
        return res

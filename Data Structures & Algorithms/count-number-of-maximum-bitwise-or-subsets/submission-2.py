class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        res = 0
        r = []

        def get_or(cur):
            max_or = 0
            for n in cur:
                max_or = max_or | n
            return max_or

        max_or = get_or(nums)

        def dfs(i, cur):
            nonlocal res
            if i == len(nums):
                if cur == max_or:
                    res += 1
                return

            dfs(i+1, cur | nums[i])
            dfs(i+1, cur)

        dfs(0, 0)
        return res

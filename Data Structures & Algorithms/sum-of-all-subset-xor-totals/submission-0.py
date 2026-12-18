class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        self.res = 0
        self.ss = []

        def xor_sum(lst):
            if lst:
                s = lst[0]
                for i in range(1, len(lst)):
                    s ^= lst[i]
                return s
            return 0

        def dfs(i):
            if i==len(nums):
                self.res += xor_sum(self.ss.copy())
                return

            self.ss.append(nums[i])
            dfs(i+1)
            self.ss.pop()
            dfs(i+1)
        dfs(0)
        return self.res
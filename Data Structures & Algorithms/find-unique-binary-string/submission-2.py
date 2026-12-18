class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        res = []

        def dfs(i, ans):
            if i == len(nums):
                if ans not in nums:
                    res.append(ans)
                    return
                else:
                    return
            dfs(i+1, ans+"0")
            dfs(i+1, ans+"1")

        dfs(0, "")
        return res[0]

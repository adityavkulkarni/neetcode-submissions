class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        res = []

        def dfs(i, ans):
            if i == len(nums):
                if ans not in res:
                    res.append(ans)
                    return
                else:
                    return
            
            for j in "01":
                dfs(i+1, j)
        
        dfs(0, "")
        return res[0]

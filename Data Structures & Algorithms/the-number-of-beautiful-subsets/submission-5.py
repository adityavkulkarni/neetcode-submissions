class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        res = 0
        
        def check(cur):
            for i in range(len(cur)):
                for j in range(i, len(cur)):
                    if abs(cur[i]-cur[j]) == k:
                        return False
            return True

        def dfs(i, cur):
            nonlocal res
            if i == len(nums):
                if len(cur): # and check(cur):
                    res += 1
                return
            if nums[i] + k not in cur and nums[i] - k not in cur:
                cur.append(nums[i])
                dfs(i+1, cur)
                cur.pop()
            dfs(i+1, cur)
        
        dfs(0, [])
        return res
            


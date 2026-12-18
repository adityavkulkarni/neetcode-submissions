class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        res = 0
        nums.sort()
        def dfs(i, cur):
            nonlocal res
            if i == len(nums):
                if len(cur): 
                    res += 1
                return
            if nums[i] + k not in cur and nums[i] - k not in cur:
                cur.append(nums[i])
                dfs(i+1, cur)
                cur.pop()
            else:
                while i + 1 < len(nums) and nums[i] == nums[i+1]:
                    i += 1
            dfs(i+1, cur)
        
        dfs(0, [])
        return res
            


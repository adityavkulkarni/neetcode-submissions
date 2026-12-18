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
                if len(cur) and check(cur):
                    res += 1
                return
            
            cur.append(nums[i])
            if len(cur) and check(cur):
                dfs(i+1, cur)
            cur.pop()
            dfs(i+1, cur)
        
        dfs(0, [])
        return res
            


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        
        for i in range(n-1):
            if i and nums[i] == nums[i-1]:
                continue
            l = i+1
            r = n-1

            while l < r:
                s = nums[l] + nums[r]

                if s == -nums[i]:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
                elif s < -nums[i]:
                    l += 1
                elif s > -nums[i]:
                    r -= 1
                
        # print(res)

        return res
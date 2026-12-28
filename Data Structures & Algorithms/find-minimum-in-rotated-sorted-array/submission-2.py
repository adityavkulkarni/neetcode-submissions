class Solution:
    def findMin(self, nums: List[int]) -> int:
        res = nums[0]
        n = len(nums)

        def bs(l, r):
            if l > r:
                return 
            nonlocal res
            m = (l+r) // 2
            res = min(res, nums[m])
            if nums[l] <= nums[m] <= nums[r]:
                res = min(res, nums[l])
                return
            if nums[l] <= nums[m]:
                bs(m+1, r)
            else:
                bs(l, m-1)
        bs(0, n-1)
        return res


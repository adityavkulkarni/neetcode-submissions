class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)

        def bs(l, r):
            if l > r:
                return -1
            m = (l+r) // 2

            if nums[m] == target:
                return m
            
            if nums[l] <= nums[m]:
                if nums[l] <= target < nums[m]:
                    return bs(l, m-1)
                else:
                    return bs(m+1, r)
            else:
                if nums[m] < target <= nums[r]:
                    return bs(m+1, r)
                else:
                    return bs(l, m-1)
        return bs(0, n-1)
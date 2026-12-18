class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        nz = 1
        for n in nums:
            product *= n 
            if n != 0:
                nz *= n
        res = []
        for n in nums:
            r = product // n if n else nz
            res.append(r)
        return res
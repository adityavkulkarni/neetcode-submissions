class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        sum = 0
        res = float('inf')

        for r in range(len(nums)):
            sum += nums[r]
            while sum >= target:
                
                res = min(res, r-l+1)
                sum -= nums[l]
                l += 1
            print(f"sum: {sum} l:{l} r:{r}")
        return 0 if res == float('inf') else res
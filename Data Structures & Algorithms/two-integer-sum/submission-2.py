class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        inv_counter = {}
        for i in range(len(nums)):
            if nums[i] not in inv_counter:
                inv_counter[nums[i]] = [i]
            else:
                inv_counter[nums[i]] += [i]
        for n in inv_counter:
            if target - n in inv_counter:
                if len(inv_counter[n]) > 1:
                    ans = inv_counter[n]
                elif len(inv_counter[target-n]) > 1:
                    ans = inv_counter[target-n]
                else:
                    ans = [inv_counter[n][0], inv_counter[target-n][0]] 
                return sorted(ans)
        
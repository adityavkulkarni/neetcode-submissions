class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = 0
        fast = 0
        while True:
            slow = nums[slow] # slow.next
            fast = nums[nums[fast]] # fast.next.next
            if nums[slow] == nums[fast]:
                break
        slow2 = 0
        while True:
            if nums[slow2] == nums[slow]:
                return nums[slow]
            slow2 = nums[slow2]
            slow = nums[slow]
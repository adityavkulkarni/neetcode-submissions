class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [set() for _ in range(len(nums) + 1)]
        cnt = {}
        for num in nums:
            if num not in cnt:
                cnt[num] = 1
            else:
                buckets[cnt[num]].remove(num)
                cnt[num] += 1
            buckets[cnt[num]].add(num)
        res = []
        i = len(nums) - 1
        while len(res) < k:
            res += list(buckets[i])
            i -= 1
        return res
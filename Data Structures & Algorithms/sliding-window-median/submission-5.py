import heapq
from collections import defaultdict

class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []
        self.deleted = defaultdict(int)
        self.len_small = 0
        self.len_large = 0
        
    def prune(self, heap, is_small=False):
        sign = -1 if is_small else 1
        while heap and self.deleted[sign * heap[0]] > 0:
            self.deleted[sign * heap[0]] -= 1
            heapq.heappop(heap)

    def addNum(self, num: int) -> None:
        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)
            self.len_small += 1
        else:
            heapq.heappush(self.large, num)
            self.len_large += 1
        self.adjust()

    def remove(self, val):
        self.deleted[val] += 1
        if self.small and val <= -self.small[0]:
            self.len_small -= 1
        else:
            self.len_large -= 1
        self.adjust()

    def adjust(self):
        while self.len_small > self.len_large + 1:
            self.prune(self.small, True)
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
            self.len_small -= 1
            self.len_large += 1
        while self.len_small < self.len_large:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)
            self.len_small += 1
            self.len_large -= 1
        self.prune(self.small, True)
        self.prune(self.large, False)

    def findMedian(self) -> float:
        if self.len_small == self.len_large:
            return (-self.small[0] + self.large[0]) / 2.0
        else:
            return float(-self.small[0])

class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        mf = MedianFinder()
        # print(f"Window: {nums[:k]}")
        for n in nums[:k]:
            mf.addNum(n)
        res = [mf.findMedian()]
        for i in range(k, len(nums) ):
            # print(f"Window: {nums[i-k+1:i+1]}")
            mf.remove(nums[i-k])
            mf.addNum(nums[i])
            res.append(mf.findMedian())
        return res
        

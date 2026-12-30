import heapq
class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []
        self.len_small = 0
        self.len_large = 0
        

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -1 * num)
        self.len_small += 1

        if self.small and self.large and (-1 * self.small[0] > self.large[0]):
            cur = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, cur)
            self.len_small -= 1
            self.len_large += 1
        self.adjust()

    def adjust(self):
        if self.len_small - self.len_large > 1:
            cur = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, cur)
            self.len_small -= 1
            self.len_large += 1
        elif self.len_large - self.len_small > 1:
            cur = heapq.heappop(self.large)
            heapq.heappush(self.small,  -1 * cur)
            self.len_small += 1
            self.len_large -= 1

    def findMedian(self) -> float:
        if self.small and self.large:
            if self.len_small == self.len_large:
                return (-1*self.small[0] + self.large[0]) / 2
            elif self.len_small > self.len_large:
                return -1 * self.small[0]
            else:
                return self.large[0]
        else:
            if self.small:
                return -1 * self.small[0]
            return self.large[0]

        
        
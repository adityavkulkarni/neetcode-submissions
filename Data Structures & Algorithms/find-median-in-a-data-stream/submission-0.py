class MedianFinder:

    def __init__(self):
        self.maxheap = []
        self.minheap = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.maxheap, -1*num)
        if(self.maxheap and self.minheap and self.minheap[0] < -(1*self.maxheap[0])):
            v = -1 * heapq.heappop(self.maxheap)
            heapq.heappush(self.minheap, v)

        if len(self.maxheap) - len(self.minheap) > 1:
            v = -1 * heapq.heappop(self.maxheap)
            heapq.heappush(self.minheap, v)
        if len(self.minheap) - len(self.maxheap) > 1:
            v = heapq.heappop(self.minheap)
            heapq.heappush(self.maxheap, -1*v)

    def findMedian(self) -> float:
        if len(self.maxheap) > len(self.minheap):
            return -1 * self.maxheap[0]
        if len(self.minheap) > len(self.maxheap):
            return self.minheap[0]
        return ((-1 * self.maxheap[0]) + self.minheap[0]) / 2
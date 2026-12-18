
class MaxHeap:
    def __init__(self):
        self.heap = []

    def push(self, item):
        # Negate the item to simulate max-heap
        heapq.heappush(self.heap, [-item[0], item[1]])

    def pop(self):
        # Pop and negate to get original max value
        return heapq.heappop(self.heap)[1]

    def peek(self):
        # Access largest without popping (negate back)
        return self.heap[0] if self.heap else None

    def is_empty(self):
        return len(self.heap) == 0


class Solution:
    def distance(self, point):
        return math.sqrt((point[1])**2 + (point[0])**2)

    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = MaxHeap()
        for p in points:
            if len(heap.heap) > k:
                heap.pop()
            heap.push([self.distance(p), p])
        return [x[1] for x in heap.heap]
        
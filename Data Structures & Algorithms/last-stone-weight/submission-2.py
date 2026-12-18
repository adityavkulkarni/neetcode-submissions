
class MaxHeap:
    def __init__(self):
        self.heap = []

    def push(self, item):
        # Negate the item to simulate max-heap
        heapq.heappush(self.heap, -item)

    def pop(self):
        # Pop and negate to get original max value
        return -heapq.heappop(self.heap)

    def peek(self):
        # Access largest without popping (negate back)
        return -self.heap[0] if self.heap else None

    def is_empty(self):
        return len(self.heap) == 0


class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = MaxHeap()
        for s in stones:
            heap.push(s)
        while len(heap.heap) > 1:
            x = heap.pop()
            y = heap.pop()
            if x == y:
                continue
            else:
                heap.push(abs(y-x))

        return heap.pop() if len(heap.heap) else 0
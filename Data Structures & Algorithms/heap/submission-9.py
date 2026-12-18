from collections import deque
class MinHeap:

    def __init__(self):
        self.heap = deque()
        self.heap.appendleft(-1)

    def push(self, val: int):
        self.heap.append(val)
        i = len(self.heap) - 1
        while i // 2 > 0 and self.heap[i] < self.heap[i // 2]:
            self.heap[i], self.heap[i // 2] = self.heap[i // 2], self.heap[i]
            i = i // 2

    def pop(self):
        if len(self.heap) == 1: return -1
        if len(self.heap) == 2: return self.heap.pop()
        res = self.heap[1]
        self.heap[1] = self.heap.pop()
        i = 1
        while (2*i) < len(self.heap):
            if (2*i + 1) < len(self.heap) and self.heap[2*i] > self.heap[2*i+1]:
                min_child = 2*i+1
            else:
                min_child = 2*i
            if self.heap[i] > self.heap[min_child]:
                self.heap[i], self.heap[min_child] = self.heap[min_child], self.heap[i]
            else:
                break
            i = min_child
        return res

    def top(self):
        return self.heap[1] if len(self.heap) > 1 else -1

    def heapify(self, nums: List[int]):
        self.heap = [-1] + nums
        for cur in range(len(self.heap)//2, 0, -1):
            i = cur
            while (2 * i) < len(self.heap):
                if self.heap[2 * i] > self.heap[2 * i + 1]:
                    min_child = 2 * i + 1
                else:
                    min_child = 2 * i
                if self.heap[i] > self.heap[min_child]:
                    self.heap[i], self.heap[min_child] = self.heap[min_child], self.heap[i]
                else:
                    break
                i = min_child
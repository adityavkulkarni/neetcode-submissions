class MinHeap:
    
    def __init__(self):
        self.heap = [-1]

    def push(self, val: int):
        self.heap.append(val)
        i = len(self.heap) - 1
        while i >= 1 and self.heap[i] < self.heap[i // 2]:
            self.heap[i], self.heap[i // 2] = self.heap[i // 2], self.heap[i]
            i = i // 2
           

    def pop(self):
        if len(self.heap) == 1:
            return None
        if len(self.heap) == 2:
            return self.heap.pop()

        res = self.heap[1]   
        # Move last value to root
        self.heap[1] = self.heap.pop()
        i = 1
        # Percolate down
        while 2 * i < len(self.heap):
            if (2 * i + 1 < len(self.heap) and 
            self.heap[2 * i + 1] < self.heap[2 * i] and 
            self.heap[i] > self.heap[2 * i + 1]):
                # Swap right child
                tmp = self.heap[i]
                self.heap[i] = self.heap[2 * i + 1]
                self.heap[2 * i + 1] = tmp
                i = 2 * i + 1
            elif self.heap[i] > self.heap[2 * i]:
                # Swap left child
                tmp = self.heap[i]
                self.heap[i] = self.heap[2 * i]
                self.heap[2 * i] = tmp
                i = 2 * i
            else:
                break
        return res

    def top(self):
        return self.heap[1] if len(self.heap) > 1 else -1
        

    def heapify(self, nums: List[int]):
        self.heap += nums
        cur = (len(self.heap) - 1) // 2
        while cur > 0:
            i = cur
            while 2*i < len(self.heap):
                if (
                    2*i+1 < len(self.heap) and
                    self.heap[2*i+1] < self.heap[i] and
                    self.heap[2*i+1] < self.heap[2*i]
                ):
                    self.heap[i], self.heap[2*i+1] = self.heap[2*i+1], self.heap[i]
                    i = 2*i+1
                elif(
                    self.heap[2*i] < self.heap[i] and
                    self.heap[2*i] < self.heap[2*i+1]
                ):
                    self.heap[i], self.heap[2*i] = self.heap[2*i], self.heap[i]
                    i = 2*i
                else:
                    break
            cur -= 1
        
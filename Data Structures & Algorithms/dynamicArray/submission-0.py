class DynamicArray:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.array = [-1] * capacity
        self.size = 0

    def get(self, i: int) -> int:
        return self.array[i]

    def set(self, i: int, n: int) -> None:
        if i >= self.capacity:
            self.resize()
        self.array[i] = n
        self.size += 1

    def pushback(self, n: int) -> None:
        if self.size >= self.capacity:
            self.resize()
        self.array[self.size] = n
        self.size += 1

    def popback(self) -> int:
        n = self.array[self.size]
        self.array[self.size] = 1
        self.size -= 1

    def resize(self) -> None:
        if self.capacity == 0:
            self.capacity = 1
        else:
            self.capacity = self.capacity * 2
        new = [-1] * self.capacity
        self.size = 0
        for i in range(len(self.array)):
            new[i] = self.array[i]
            self.size += 1
        self.array = new

    def getSize(self) -> int:
        return len([x for x in self.array if x != -1])

    def getCapacity(self) -> int:
        return self.capacity
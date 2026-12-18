class MinStack:
    def __init__(self):
        self._top = -1
        self.min = 2 ** 31 - 1
        self.arr = []

    def push(self, val: int) -> None:
        self._top += 1
        self.arr.append(val)
        self.min = min(val, self.min)

    def pop(self) -> None:
        val = self.arr.pop(self._top)
        self._top -= 1
        if self._top > -1 and val == self.min:
            self.min = min(self.arr)
        elif self._top == -1:
            self.min = 2 ** 31 - 1
        return val

    def top(self) -> int:
        return self.arr[self._top]

    def getMin(self) -> int:
        return self.min
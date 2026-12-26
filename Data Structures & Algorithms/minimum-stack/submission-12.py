class MinStack:
    def __init__(self):
        self.stack = []
        

    def push(self, val: int) -> None:
        m = min(val, self.getMin() if self.stack else val)
        self.stack.append((val, m))

    def pop(self) -> None:
        return self.stack.pop()[0]
        
    def top(self) -> int:
        return self.stack[-1][0]

    def getMin(self) -> int:
        return self.stack[-1][1]
        

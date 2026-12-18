class Stack:
    def __init__(self):
        self.top = -1
        self.array = [-1] * 1000
    def push(self, n):
        self.top += 1
        self.array[self.top] = n
    def pop(self):
        if self.top == -1:
            return -1
        n = self.array[self.top]
        self.top -= 1
        return n

class Solution:
    def isValid(self, s: str) -> bool:
        stack = Stack()
        paranthesis = {"[": "]", "(": ")", "{": "}"}
        for i in s:
            if i in paranthesis:
                stack.push(i)
            else:
                o = stack.pop()
                if o == -1: return False
                if paranthesis[o] != i: return False
        if stack.top == -1 : return True
        return False
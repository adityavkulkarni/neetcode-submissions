class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = 0
        stack = deque()
        for token in tokens:
            if token not in ['+', '-', '*', '/']:
                stack.append(int(token))
            else:
                op2 = stack.pop()
                if len(stack) == 0:
                    return op2
                op1 = stack.pop()
                if token == '+':
                    res = op1 + op2
                elif token == '-':
                    res = op1 - op2
                elif token == '*':
                    res = op1 * op2
                elif token == '/':
                    res = op1 / op2
                stack.append(int(res))
        return stack.pop()
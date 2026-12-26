class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            "}": "{",
            ")": "(",
            "]": "["
        }

        stack = []

        for p in s:
            if p not in pairs:
                stack.append(p)
            else:
                if len(stack) == 0 or stack.pop() != pairs[p]:
                    return False
        return True if len(stack) == 0 else False
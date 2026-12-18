class Solution:
    def hwt(self, n):
        count = 0
        while n:
            if n & 1 == 1:
                count += 1
            n = n >> 1
        return count

    def countBits(self, n: int) -> List[int]:
        return [self.hwt(i) for i in range(n+1)]
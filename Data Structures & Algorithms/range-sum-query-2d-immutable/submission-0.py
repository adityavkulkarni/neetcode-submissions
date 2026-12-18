class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.row_pre = []
        row, col = len(matrix), len(matrix[0])
        for r in range(row):
            cur = []
            for c in range(col):
                cur.append(matrix[r][c])
            self.row_pre.append(self.prefix(cur))

    def prefix(self, lst):
        pre = [lst[0]]
        for i in range(1, len(lst)):
            pre.append(lst[i] + pre[i - 1])
        return pre

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total = 0
        for r in range(row1, row2+1):
            row_left = 0 if col1 == 0 else self.row_pre[r][col1 - 1]
            total += self.row_pre[r][col2] - row_left
        return total
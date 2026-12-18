class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.rows = len(matrix)
        self.cols = len(matrix[0])

        self.pre = [[matrix[i][j] for j in range(self.cols)] for i in range(self.rows)]

        for r in range(self.rows):
            for c in range(1, self.cols):
                self.pre[r][c] = self.pre[r][c-1] + matrix[r][c]

        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        sum = 0
        for r in range(row1, row2+1):
            sum +=  self.pre[r][col2] - (self.pre[r][col1-1] if col1 > 0 else 0)
        return sum

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)
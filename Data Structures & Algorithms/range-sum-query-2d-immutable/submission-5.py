class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.rows = len(matrix)
        self.cols = len(matrix[0])

        self.pre = [[0 for j in range(self.cols+1)] for i in range(self.rows+1)]

        for r in range(self.rows):
            prefix = 0
            for c in range(self.cols):
                prefix += matrix[r][c]
                above = self.pre[r][c+1]
                self.pre[r+1][c+1] = prefix + above

        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        bottom_r = self.pre[row2+1][col2+1]
        above = self.pre[row1][col2+1]
        left = self.pre[row2+1][col1]
        top_l = self.pre[row1][col1]
        return bottom_r - above - left + top_l

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)
class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        row, col = len(matrix), len(matrix[0])
        self.pre_mat = [[0] * (col+1) for i in range(row+1)]
        for i in range(row):
            pre = 0
            for j in range(col):
                pre += matrix[i][j]
                self.pre_mat[i+1][j+1] = pre + self.pre_mat[i][j+1]


    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1 = row1 + 1
        col1 = col1 + 1
        row2 = row2 + 1
        col2 = col2 + 1

        total = self.pre_mat[row2][col2] - self.pre_mat[row1-1][col2] - self.pre_mat[row2][col1-1] + self.pre_mat[row1-1][col1-1]
        return total
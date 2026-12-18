class Solution:
    def checkDup(self, l):
        l = [r for r in l if r != "."]
        if len(l) != len(set(l)):
            return True
        return False

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        c_cnt = r_cnt = len(board)
        # Rows
        for row in board:
            if self.checkDup(row):
                return False

        # columns
        for c in range(c_cnt):
            col = []
            for r in range(r_cnt):
                col.append(board[r][c])
            if self.checkDup(col):
                return False

        for r in range(0, r_cnt-3, 3):
            for c in range(0, c_cnt-3, 3):
                sub_grid = []
                for r_i in range(3):
                    for c_i in range(3):
                        sub_grid.append(board[r_i][c+c_i])
                if self.checkDup(sub_grid):
                    return False
        return True
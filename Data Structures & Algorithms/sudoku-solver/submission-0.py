class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        n = len(board)

        def valid(v, r, c):
            if (v in board[r]):
                return False
            for row in range(9):
                if board[row][c] == v:
                    return False
            rg = (r // 3) * 3
            cg = (c // 3) * 3

            for i in range(3):
                for j in range(3):
                    if board[rg+i][cg+j] == v:
                        return False
            return True


        def dfs(r, c):
            if r == n:
                return True
            if c == n:
                return dfs(r+1, 0)
            
            if board[r][c] != '.':
                return dfs(r, c+1)
            
            for i in range(1, 10):
                if valid(str(i), r, c):
                    board[r][c] = str(i)
                    if dfs(r, c+1): return True
                    board[r][c] = "."
            return False

        dfs(0, 0)

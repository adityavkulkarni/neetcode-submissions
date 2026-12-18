class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        cur_row = {i: set() for i in range(n)}
        cur_col = {i: set() for i in range(n)}
        cur_grid = {(i, j): set() for i in range(n // 3) for j in range(n // 3)}
        # Rows
        for r in range(n):
            for c in range(n):
                if board[r][c] != ".":
                    if board[r][c] in cur_row[r]: 
                        return False
                    cur_row[r].add(board[r][c])
                    if board[r][c] in cur_col[c]: 
                        return False
                    cur_col[c].add(board[r][c])
                    if board[r][c] in cur_grid[(r//3,c//3)]: 
                        return False
                    cur_grid[(r // 3, c // 3)].add(board[r][c])
        return True
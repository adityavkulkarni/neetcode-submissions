class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        R = len(board)
        C = len(board[0])

        def dfs(r, c, i):
            if i == len(word):
                return True
            if r < 0 or c < 0 or r >= R or c >= C or i > len(word) or word[i] != board[r][c]:
                return False
            board[r][c] = "#"
            for dr, dc in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                if dfs(r+dr, c+dc, i+1): 
                    return True
            board[r][c] = word[i]
            return False



        for r in range(R):
            for  c in range(C):
                if dfs(r,c, 0):
                    return True
        return False
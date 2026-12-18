class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        row_l = 0
        row_r = m - 1

        while row_l <= row_r:
            row_mid = (row_l + row_r) // 2
            col_l = 0
            col_r = n - 1
            while col_l <= col_r:
                col_mid = (col_l + col_r) // 2
                if matrix[row_mid][col_mid] == target:
                    return True
                elif matrix[row_mid][col_mid] > target:
                    col_r = col_mid - 1
                elif matrix[row_mid][col_mid] < target:
                    col_l = col_mid + 1
            # Not in row
            if col_r <= 0 and col_l < n:
                row_r = row_mid - 1
                # row_l = row_mid + 1
            elif col_l >= n and col_r > 0:
                row_l = row_mid + 1
            elif col_r <= 0 and col_l >= n:
                row_l = row_mid + 1
            else:
                return False
        return False
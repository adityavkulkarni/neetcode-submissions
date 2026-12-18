class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        r = len(obstacleGrid)
        c = len(obstacleGrid[0])
        p_row = [0] * c
        p_row[-1] = 1 # goal
        for i in range(r-1, -1, -1):
            dp = [0] * c
            for j in range(c-1, -1, -1):
                if obstacleGrid[i][j] == 0:
                    dp[j] = p_row[j] + (dp[j+1] if j+1 < c else 0)
            p_row = dp
        return dp[0]
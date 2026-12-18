class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        p_row = [0] * n
        p_row[-1] = 1 # goal
        for i in range(m-1, -1, -1):
            dp = [0] * n
            for j in range(n-1, -1, -1):
                dp[j] = p_row[j] + (dp[j+1] if j+1 < n else 0)
            p_row = dp
        return dp[0]
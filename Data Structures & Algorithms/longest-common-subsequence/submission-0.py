class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        c = len(text2)
        r = len(text1)
        dp = [[0 for j in range(c+1)] for i in range(r+1)] # +1 for out of bound
        for i in range(r-1, -1, -1):
            for j in range(c-1, -1, -1):
                match = 1 if text1[i] == text2[j] else 0
                dp[i][j] = (
                    match + 
                    max(
                        dp[i+1][j],
                        dp[i+1][j+1],
                        dp[i][j+1]
                    )
                )
        return dp[0][0]

class Solution:
    def lcs(self, s1: str, s2: str, n: int, m: int, dp: list[list[int]]) -> int:
        if n == 0 or m == 0:
            return 0

        if dp[n][m] != -1:
            return dp[n][m]

        if s1[n - 1] == s2[m - 1]:
            dp[n][m] = 1 + self.lcs(s1, s2, n - 1, m - 1, dp)
        else:
            op1 = self.lcs(s1, s2, n - 1, m, dp)
            op2 = self.lcs(s1, s2, n, m - 1, dp)
            dp[n][m] = max(op1, op2)

        return dp[n][m]

    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        rev_s = s[::-1]
        dp = [[-1] * (n + 1) for _ in range(n + 1)]
        return self.lcs(s, rev_s, n, n, dp)
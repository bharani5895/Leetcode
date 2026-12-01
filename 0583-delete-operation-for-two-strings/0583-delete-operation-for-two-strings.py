class Solution:
    def longest(self, s1: str, s2: str, n: int, m: int, dp: list[list[int]]) -> int:
        if n == 0 or m == 0:
            return 0

        if dp[n][m] == -1:
            if s1[n - 1] == s2[m - 1]:
                dp[n][m] = 1 + self.longest(s1, s2, n - 1, m - 1, dp)
            else:
                case1 = self.longest(s1, s2, n, m - 1, dp)
                case2 = self.longest(s1, s2, n - 1, m, dp)
                dp[n][m] = max(case1, case2)

        return dp[n][m]

    def minDistance(self, s1: str, s2: str) -> int:
        n = len(s1)
        m = len(s2)
        dp = [[-1] * (m + 1) for _ in range(n + 1)]

        lcs = self.longest(s1, s2, n, m, dp)
        return n + m - 2*lcs
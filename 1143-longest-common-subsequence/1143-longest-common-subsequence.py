"""class Solution:
    def longestcs(self, s1: str, s2: str, i: int, j: int, dp: list[list[int]]) -> int:
        if i == len(s1) or j == len(s2):
            return 0
        if dp[i][j] != -1:
            return dp[i][j]

        if s1[i] == s2[j]:
            dp[i][j] = 1 + self.longestcs(s1, s2, i + 1, j + 1, dp)
        else:
            case1 = self.longestcs(s1, s2, i, j + 1, dp)
            case2 = self.longestcs(s1, s2, i + 1, j, dp)
            dp[i][j] = max(case1, case2)
            
        return dp[i][j]

    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n, m = len(text1), len(text2)
        dp = [[-1] * m for _ in range(n)]
        return self.longestcs(text1, text2, 0, 0, dp)"""



"""class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        def dfs(i: int, j: int) -> int:
            if i == len(text1) or j == len(text2):
                return 0
            if text1[i] == text2[j]:
                return 1 + dfs(i + 1, j + 1)
            return max(dfs(i + 1, j), dfs(i, j + 1))

        return dfs(0, 0)"""

#brute force 
"""class Solution:
    def lcs(self,s1,s2,n,m):
        if n==0 or m==0:
            return 0
        if s1[n-1]==s2[m-1]:
            return 1+self.lcs(s1,s2,n-1,m-1)

        op1=self.lcs(s1,s2,n-1,m)
        op2=self.lcs(s1,s2,n,m-1)
        return max(op1,op2)

    def longestCommonSubsequence(self, s1: str, s2: str) -> int:
        n=len(s1)
        m=len(s2)
        return self.lcs(s1,s2,n,m)"""


#dp applied
class Solution:
    def lcs(self, s1, s2, n, m, dp: list[list[int]]) -> int:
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

    def longestCommonSubsequence(self, s1: str, s2: str) -> int:
        n = len(s1)
        m = len(s2)
        dp = [[-1] * (m + 1) for _ in range(n + 1)]
        return self.lcs(s1, s2, n, m, dp)
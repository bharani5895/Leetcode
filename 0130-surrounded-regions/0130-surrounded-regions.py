class Solution:
    def solve(self, board):
        if not board or not board[0]:
            return

        m = len(board[0])  # columns
        n = len(board)     # rows

        def dfs(i: int, j: int) -> None:
            if i < 0 or i >= n or j < 0 or j >= m or board[i][j] != "O":
                return
            board[i][j] = "S"
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        # 1. Mark all border-connected 'O' regions as safe ('S')
        for i in range(n):
            if board[i][0] == "O":
                dfs(i, 0)
            if board[i][m - 1] == "O":
                dfs(i, m - 1)

        for j in range(m):
            if board[0][j] == "O":
                dfs(0, j)
            if board[n - 1][j] == "O":
                dfs(n - 1, j)

        # 2. Capture surrounded 'O' -> 'X', restore safe 'S' -> 'O'
        for i in range(n):
            for j in range(m):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] == "S":
                    board[i][j] = "O"
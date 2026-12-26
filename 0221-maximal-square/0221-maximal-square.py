class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        # recursive: top down
        row, col = len(matrix), len(matrix[0])
        square = {}  # map each (r, c) -> maxLength of square

        def helper(r, c):
            if r >= row or c >= col:
                return 0

            if (r, c) not in square:
                down = helper(r + 1, c)
                right = helper(r, c + 1)
                diag = helper(r + 1, c + 1)

                square[(r, c)] = 0
                if matrix[r][c] == "1":
                    square[(r, c)] = 1 + min(down, right, diag)

            return square[(r, c)]

        helper(0, 0)
        return max(square.values()) ** 2
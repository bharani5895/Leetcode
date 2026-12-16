class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights or not heights[0]:
            return []
        rows = len(heights)
        cols = len(heights[0])
        pacific_seen = [[False] * cols for _ in range(rows)]
        atlantic_seen = [[False] * cols for _ in range(rows)]
        def dfs(i: int, j: int, seen: list[list[bool]]) -> None:
            seen[i][j] = True
            curr = heights[i][j]
            # Up: (i - 1, j)
            if i - 1 >= 0 and not seen[i - 1][j] and heights[i - 1][j] >= curr:
                dfs(i - 1, j, seen)
            # Down: (i + 1, j)
            if i + 1 < rows and not seen[i + 1][j] and heights[i + 1][j] >= curr:
                dfs(i + 1, j, seen)
            # Left: (i, j - 1)
            if j - 1 >= 0 and not seen[i][j - 1] and heights[i][j - 1] >= curr:
                dfs(i, j - 1, seen)
            # Right: (i, j + 1)
            if j + 1 < cols and not seen[i][j + 1] and heights[i][j + 1] >= curr:
                dfs(i, j + 1, seen)
        # Pacific border: top row (i = 0) and left column (j = 0)
        for i in range(rows):
            dfs(i, 0, pacific_seen)
        for j in range(cols):
            dfs(0, j, pacific_seen)
        # Atlantic border: bottom row (i = rows - 1) and right column (j = cols - 1)
        for i in range(rows):
            dfs(i, cols - 1, atlantic_seen)
        for j in range(cols):
            dfs(rows - 1, j, atlantic_seen)
        ans = []
        for i in range(rows):
            for j in range(cols):
                if pacific_seen[i][j] and atlantic_seen[i][j]:
                    ans.append([i, j])

        return ans
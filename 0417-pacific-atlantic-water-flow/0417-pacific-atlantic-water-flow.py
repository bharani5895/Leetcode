class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        if not heights or not heights[0]:
            return []

        rows = len(heights)
        cols = len(heights[0])

        pacific = [[False] * cols for _ in range(rows)]
        atlantic = [[False] * cols for _ in range(rows)]

        def dfs(i,j, visited):
            visited[i][j] = True
            curr_h = heights[i][j]

            if i - 1 >= 0 and not visited[i - 1][j] and heights[i - 1][j] >= curr_h:
                dfs(i - 1, j, visited)
            if i + 1 < rows and not visited[i + 1][j] and heights[i + 1][j] >= curr_h:
                dfs(i + 1, j, visited)
            if j - 1 >= 0 and not visited[i][j - 1] and heights[i][j - 1] >= curr_h:
                dfs(i, j - 1, visited)
            if j + 1 < cols and not visited[i][j + 1] and heights[i][j + 1] >= curr_h:
                dfs(i, j + 1, visited)

        # Top & bottom edges
        for j in range(cols):
            dfs(0, j, pacific)
            dfs(rows - 1, j, atlantic)

        # Left & right edges
        for i in range(rows):
            dfs(i, 0, pacific)
            dfs(i, cols - 1, atlantic)

        result = []
        for i in range(rows):
            for j in range(cols):
                if pacific[i][j] and atlantic[i][j]:
                    result.append([i, j])

        return result
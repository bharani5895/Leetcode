class Solution:
    def dfs(self, grid, n, m, i, j, vist):
        vist[i][j] = True
        currentcelperi = 4
        othercelperi = 0

        # Check up, down, left, right
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ni, nj = i + di, j + dj

            # Stay inside the grid
            if 0 <= ni < n and 0 <= nj < m:
                if grid[ni][nj] == 1:
                    # Neighbor is land -> this side is shared, not part of outer perimeter
                    othercelperi += 1

                    # Visit unvisited land and add its perimeter to our total
                    if not vist[ni][nj]:
                        currentcelperi += self.dfs(grid, n, m, ni, nj, vist)

        return currentcelperi - othercelperi

    def islandPerimeter(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        vist = [[False] * m for _ in range(n)]

        # Find the first land cell and start DFS from there
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    return self.dfs(grid, n, m, i, j, vist)

        return 0
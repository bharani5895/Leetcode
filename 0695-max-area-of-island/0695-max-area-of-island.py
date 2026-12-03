class Solution:

    def dfs(self, grid, n, m, i, j, vist):

        if i < 0 or j < 0 or i >= n or j >= m:
            return 0

        if grid[i][j] == 0 or vist[i][j]:
            return 0

        vist[i][j] = True

        area = 1

        area += self.dfs(grid, n, m, i+1, j, vist)
        area += self.dfs(grid, n, m, i-1, j, vist)
        area += self.dfs(grid, n, m, i, j+1, vist)
        area += self.dfs(grid, n, m, i, j-1, vist)

        return area

    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:

        n = len(grid)
        m = len(grid[0])

        vist = [[False] * m for _ in range(n)]

        max_area = 0

        for i in range(n):
            for j in range(m):

                if grid[i][j] == 1 and not vist[i][j]:

                    island_area = self.dfs(grid, n, m, i, j, vist)

                    max_area = max(max_area, island_area)

        return max_area
"""class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        maxvisited=[]
        vist = [[False] * m for _ in range(n)]
        island_count = 0
        max_area = max(max_area,island_area)  
        
        for i in range(n):
            for j in range(m):
                island_area=0
                if grid[i][j] == "1" and not vist[i][j]:
                    island_count += 1
                    island_area+=1
                    self.dfs(grid, n, m, i, j, vist)
                    
        return island_count"""
class Solution:
    def dfs(self, grid: list[list[str]], n: int, m: int, i: int, j: int, vist: list[list[bool]]) -> None:
        vist[i][j] = True
        
        if i + 1 < n and j<m and grid[i + 1][j] == "1" and not vist[i + 1][j]:
            self.dfs(grid, n, m, i + 1, j, vist)
            
        if i - 1 >= 0 and j<m and grid[i - 1][j] == "1" and not vist[i - 1][j]:
            self.dfs(grid, n, m, i - 1, j, vist)
            
        if i<n and j + 1 < m and grid[i][j + 1] == "1" and not vist[i][j + 1]:
            self.dfs(grid, n, m, i, j + 1, vist)
            
        if i<n and j - 1 >= 0 and grid[i][j - 1] == "1" and not vist[i][j - 1]:
            self.dfs(grid, n, m, i, j - 1, vist)

    def numIslands(self, grid: list[list[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        vist = [[False] * m for _ in range(n)]
        island_count = 0
        
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1" and not vist[i][j]:
                    island_count += 1
                    self.dfs(grid, n, m, i, j, vist)
                    
        return island_count
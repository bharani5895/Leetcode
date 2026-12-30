class Solution:
    def findBall(self, grid: list[list[int]]) -> list[int]:
        m = len(grid)
        n = len(grid[0])
        
        res = []
        
        for j in range(n):
            row = 0
            col = j
            stuck = False
            
            while row < m:
                if grid[row][col] == 1:
                    next_col = col + 1
                else:
                    next_col = col - 1
                
                if next_col < 0 or next_col >= n:
                    stuck = True
                    break
                
                if grid[row][col] != grid[row][next_col]:
                    stuck = True
                    break
                
                col = next_col
                row += 1
            
            if stuck:
                res.append(-1)
            else:
                res.append(col)
                
        return res
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        maxarea = 0

        def dfs(r,c):
            area = 0
            if r<0 or r >= rows or c<0 or c >= cols:
                return 0
            
            if grid[r][c] == 0:
                return 0
            elif grid[r][c] == 1:
                area += 1
                grid[r][c] = 0
                area += dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1)
            return area

        for r in range(rows):
            for c in range(cols):
                area = dfs(r,c)
                maxarea = max(area,maxarea)
        
        return maxarea
                
        
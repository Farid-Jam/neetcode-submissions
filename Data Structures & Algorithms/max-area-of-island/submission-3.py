class Solution:
    directions = ((1,0), (0,1), (-1,0), (0,-1))
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        m = len(grid)
        n = len(grid[0])

        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] == 0:
                return 0
            
            grid[r][c] = 0

            area = 0
            for dr, dc in self.directions:
                area += dfs(r + dr, c + dc)
            
            return 1 + area
        
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    area = dfs(r, c)
                    res = max(area, res)
        
        return res
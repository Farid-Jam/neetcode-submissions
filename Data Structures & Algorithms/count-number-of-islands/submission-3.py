class Solution:
    directions = ((1,0), (0,1), (-1,0), (0,-1))
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        m = len(grid)
        n = len(grid[0])

        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] == '0':
                return
            
            grid[r][c] = '0'

            for dr, dc in self.directions:
                dfs(r + dr, c + dc)
        
        for r in range(m):
            for c in range(n):
                if grid[r][c] == '1':
                    res += 1
                    dfs(r, c)
        
        return res
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        row = len(grid)
        col = len(grid[0])

        def dfs(r, c):
            if 0 > r or r >= row or 0 > c or c >= col:
                return
            if grid[r][c] == "0":
                return
            grid[r][c] = "0"
            dfs(r + 1, c)
            dfs(r, c + 1)
            dfs(r - 1, c)
            dfs(r, c - 1)
        
        island = 0

        for i in range(row):
            for j in range(col):
                if grid[i][j] == "1":
                    island += 1
                    dfs(i, j)
        return island
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])

        def dfs(r, c):
            if 0 > r or r >= row or 0 > c or c >= col:
                return 0
            if grid[r][c] == 0:
                return 0
            grid[r][c] = 0
            area = 1 + dfs(r + 1, c) + dfs(r, c + 1) + dfs(r - 1, c) + dfs(r, c - 1)
            return area

        max_area = 0
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1:
                    max_area = max(max_area, dfs(i, j))
        return max_area
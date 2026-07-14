class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        row = len(heights)
        col = len(heights[0])
        
        def dfs(r, c, visited, prevHeight):
            if 0 > r or r >= row or 0 > c or c >= col:
                return
            if (r, c) in visited:
                return
            if heights[r][c] < prevHeight:
                return
            visited.add((r, c))

            dfs(r + 1, c, visited, heights[r][c])
            dfs(r, c + 1, visited, heights[r][c])
            dfs(r - 1, c, visited, heights[r][c])
            dfs(r, c - 1, visited, heights[r][c])
        
        pacific = set()
        atlantic = set()
        for r in range(row):
            dfs(r, 0, pacific, heights[r][0])
            dfs(r, col - 1, atlantic, heights[r][col - 1])
        
        for c in range(col):
            dfs(0, c, pacific, heights[0][c])
            dfs(row - 1, c, atlantic, heights[row - 1][c])

        ans = []

        for i in range(row):
            for j in range(col):
                if (i, j) in pacific and (i, j) in atlantic:
                    ans.append([i, j])
        return ans
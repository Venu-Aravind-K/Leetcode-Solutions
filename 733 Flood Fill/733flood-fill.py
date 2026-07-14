class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        org = image[sr][sc]
        
        if org == color:
            return image

        row = len(image)
        col = len(image[0])
        
        def dfs(r, c):
            if 0 > r or r >= row or 0 > c or c >= col:
                return
            if image[r][c] != org:
                return
            image[r][c] = color

            dfs(r + 1, c)
            dfs(r, c + 1)
            dfs(r - 1, c)
            dfs(r, c - 1) 
        
        dfs(sr, sc)
        return image
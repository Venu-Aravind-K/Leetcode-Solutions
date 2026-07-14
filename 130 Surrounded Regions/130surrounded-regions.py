class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        row = len(board)
        col = len(board[0])

        def dfs(r, c):
            if 0 > r or r >= row or 0 > c or c >= col:
                return
            if board[r][c] != "O":
                return
            
            board[r][c] = "#"
            
            dfs(r + 1, c)
            dfs(r, c + 1)
            dfs(r - 1, c)
            dfs(r, c - 1)
        
        for i in range(row):
            for j in range(col):
                if i == 0 or j == 0 or i == row - 1 or j == col -1:
                    if board[i][j] == "O":
                        dfs(i, j)
        
        for i in range(row):
            for j in range(col):
                if board[i][j] == "O":
                    board[i][j] = "X"
                if board[i][j] == "#":
                    board[i][j] = "O"
        return board
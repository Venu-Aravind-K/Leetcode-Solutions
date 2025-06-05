class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.

        """
        
        row = []
        col = []

    # Step 1: Find all rows and columns that contain a 0
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    row.append(i)
                    col.append(j)

    # Step 2: Set rows to 0
        for i in row:
            for j in range(len(matrix[0])):
                matrix[i][j] = 0

    # Step 3: Set columns to 0
        for j in col:
            for i in range(len(matrix)):
                matrix[i][j] = 0

        return matrix

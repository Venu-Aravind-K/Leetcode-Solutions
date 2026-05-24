class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        m = len(mat)
        n = len(mat[0])

        q = deque()
        visited = set()

        for i in range(m):
            for j in range(n):
                if mat[i][j] == 0:
                    q.append(([i, j], 0))
        
        while q:
            for _ in range(len(q)):
                rc, step = q.popleft()
                r, c = rc
                for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
                    nx, ny = dx + r, dy + c
                    if 0 <= nx < m and 0 <= ny < n and (nx, ny) not in visited and mat[nx][ny] == 1:
                        mat[nx][ny] = step + 1
                        visited.add((nx, ny))
                        q.append(([nx, ny], step + 1))
        return mat
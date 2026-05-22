class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        time = 0
        fresh = 0
        q = collections.deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1

        while q and fresh:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                    nx, ny = r + dx, c + dy
                    if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == 1:
                        q.append((nx, ny))
                        grid[nx][ny] = 2
                        fresh -= 1
            time += 1

        return time if fresh == 0 else -1

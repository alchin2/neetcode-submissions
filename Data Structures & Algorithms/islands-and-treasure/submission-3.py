class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m, n = len(grid), len(grid[0])
        INF = 2147483647
        direction = [(1,0),(0,1),(-1,0),(0,-1)]

        def bfs(row, col):
            q = deque([(row, col, 0)])
            while q:
                row, col, step = q.popleft()
                for r, c in direction:
                    nr, nc = row + r, col + c
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > step + 1:
                        grid[nr][nc] = step + 1
                        q.append((nr, nc, step + 1))

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    bfs(i, j)

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid[0])
        n = len(grid)
        Q = deque()
        for i in range(n): 
            for j in range(m): 
                if grid[i][j] == 2: 
                    Q.append((0, i, j))
        max_time = 0
        dx_dy = [(0,1), (0,-1), (1,0), (-1, 0)]

        while Q: 
            prev_time, x, y = Q.popleft()
            for dx, dy in dx_dy :
                nx = x + dx
                ny = y + dy
                if (0 <= nx < n) and (0 <= ny < m) and grid[nx][ny]==1: 
                    grid[nx][ny] = 2
                    Q.append((prev_time+1, nx, ny))
                    max_time = max(max_time, prev_time + 1)
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    return -1
                
        return max_time
                



            


        
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # multi source bfs - O(m x n) time and space 
        if not grid: return 

        ROWS, COLS= len(grid), len(grid[0])
        INF = 2147483647
        q= deque()

        # prework - add all chest cells to queue 
        for r in range(ROWS): 
            for c in range(COLS): 
                if grid[r][c] == 0: 
                    q.append((r,c))
        
        # add value to queue if in bounds and not already visited
        def addRoom(r,c, dist): 
            if 0 <= r < ROWS and 0 <= c < COLS and grid[r][c] == INF:
                grid[r][c]= dist
                q.append((r,c))

        # multi source bfs 
        while q:
            r, c= q.popleft()
            next_dist= grid[r][c] + 1

            addRoom(r+1, c, next_dist)
            addRoom(r-1, c, next_dist)
            addRoom(r, c+1, next_dist)
            addRoom(r, c-1, next_dist)



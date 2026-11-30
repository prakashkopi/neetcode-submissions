class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # multi source bfs - O(m x n)
        rows, cols= len(grid), len(grid[0])
        q= deque()
        time = fresh = 0

        # prework - count fresh oranges 
        for r in range(rows): 
            for c in range(cols): 
                # append starting indices of rotten oranges
                if grid[r][c] == 2: 
                    q.append((r,c))
                if grid[r][c] == 1: fresh +=1
        
        # bfs until all rotten 
        while q and fresh > 0:
            for _ in range(len(q)):
                r,c= q.popleft() 
                # go in all 4 directions
                for dr, dc in [(0, 1), (0, -1), (1,0), (-1, 0)]:
                    row, col= r + dr, c + dc
                    # if in bounds and fresh, mark rotten and decrement fresh count
                    if (row in range(rows) and col in range(cols) and grid[row][col] == 1): 
                        grid[row][col] = 2 
                        q.append((row, col))
                        fresh -= 1
            # increment after a full bfs level (all 4 directions)
            time += 1
    
        # if we infected all oranges, return the time taken else -1
        return time if fresh == 0 else -1


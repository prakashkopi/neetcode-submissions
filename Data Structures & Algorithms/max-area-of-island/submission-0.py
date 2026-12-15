class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid: return 0 

        rows, cols = len(grid), len(grid[0])
        directions= [(0,1), (0,-1), (1,0), (-1,0)]

        def dfs(r,c): 
            # if out of bounds or already visited, return 0 
            if r < 0 or r == rows or c < 0 or c == cols or grid[r][c] == 0: 
                return 0
            
            grid[r][c]= 0 # mark visited
            # calculate area
            area= 1 
            for dr, dc in directions: 
                area += dfs(r + dr,c + dc)
            return area
        
        maxArea= 0 
        for r in range(rows): 
            for c in range(cols): 
                if grid[r][c] == 1: 
                    maxArea= max(maxArea, dfs(r,c))
        return maxArea
        

            
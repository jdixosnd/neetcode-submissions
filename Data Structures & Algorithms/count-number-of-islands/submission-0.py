class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        DIRECTIONS = [(1,0),(0,1),(-1,0),(0,-1)]
        ROWS = len(grid)
        COLS = len(grid[0])
        def isValid(r,c):
            if 0 <= r < ROWS and 0 <= c < COLS:
                return True
            return False

        def dfs(row,col):
            seen.add((row,col))
            if grid[row][col] == '1':
                for d in DIRECTIONS:
                    if isValid(row+d[0],col+d[1]) and (row+d[0],col+d[1]) not in seen:
                        dfs(row+d[0],col+d[1])
                
        
        seen = set()
        total_islands = 0
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == '1' and (row,col) not in seen:
                    total_islands+=1
                    #seen.add((row,col))
                    dfs(row,col)
        return total_islands
from collections import defaultdict
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid),len(grid[0])
        score_vals =defaultdict()
        DIRECTIONS = [(1,0),(-1,0),(0,1),(0,-1)]
        total_fresh = 0
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    total_fresh +=1
        if total_fresh == 0:
            return 0
        def isValid(ur,uc):
            if 0<=ur<ROWS and 0<=uc<COLS:
                return True
            return False

        def dfs(r, c, minute):
            for dr,dc in DIRECTIONS:
                ur = r+dr
                uc = c+dc
                if isValid(ur,uc) and grid[ur][uc] == 1:
                    next_minute = minute + 1
                    if next_minute < score_vals.get((ur, uc), float("inf")):
                        score_vals[(ur,uc)] = next_minute
                        dfs(ur,uc,next_minute)
                

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 2:
                    dfs(row, col,0)
        
        max_minutes = -1
        for key in score_vals.keys():
            if score_vals[key] > max_minutes:
                max_minutes = score_vals[key]
        if len(score_vals) != total_fresh:
            return -1
        return max_minutes

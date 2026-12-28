class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows , cols = len(grid), len(grid[0])
        seen = set()
        biggestIsland = 0
        DIRECTIONS = [(0,1),(0,-1),(1,0),(-1,0)]
        def isValid(r,c):
            if 0<=r<rows and 0<=c<cols:
                return True
            return False
        def dfs(r,c):
            area = 1
            seen.add((r,c))
            for dr, dc in DIRECTIONS:
                ur,uc = r+dr,c+dc
                if (ur,uc) not in seen and isValid(ur,uc):
                    if (grid[ur][uc] == 1):
                        
                        area+=dfs(ur,uc)
            return area
        for r in range(rows):
            for c in range(cols):
                if (r,c) not in seen and grid[r][c] == 1:
                    area = dfs(r,c)
                    biggestIsland = max(biggestIsland,area)
        return biggestIsland
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m,n = len(heights),len(heights[0])
        DIRECTIONS = [(1,0),(-1,0),(0,1),(0,-1)]
        ans = []
        reachableFromHere = set()
        def reachedPacific(r,c):
            if r < 0 or c < 0:
                return True
            return False
        
        def reachedAtlantic(r,c):
            if r >= m or c >=n:
                return True
            return False
        
        def dfs(row,col,reached,visited):
            for r,c in DIRECTIONS:
                ur = row+r
                uc = col+c
                if (ur,uc) in reachableFromHere and heights[ur][uc] <= heights[row][col]:
                    reached.add("P")
                    reached.add("A")
                    return
                if (ur,uc) not in visited:
                    visited.add((ur,uc))
                    if reachedPacific(ur,uc):
                        reached.add("P")
                    if reachedAtlantic(ur,uc):
                        reached.add("A")
                    if not reachedPacific(ur,uc) and not reachedAtlantic(ur,uc):
                        if heights[ur][uc] <= heights[row][col]:
                            dfs(ur,uc,reached,visited)
                
        for row in range(m):
            for col in range(n):
                reached = set()
                visited = set()
                dfs(row,col,reached,visited)
                if "P" in reached and "A" in reached:
                    ans.append([row,col])
                    reachableFromHere.add((row,col))
        return ans
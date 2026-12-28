import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        DIRECTIONS  = [(1,0),(-1,0),(0,1),(0,-1)]
        heap = []
        
        m,n = len(grid),len(grid[0])
        if m ==1 and n==1:
            return grid[0][0]
        ans = grid[0][0]
        visited= set()
        def isValid(x,y):
            if 0<=x<m and 0<=y<n:
                return True
            return False

        def explore(x,y):
            nonlocal ans
            for dx,dy in DIRECTIONS:
                
                ux = dx + x
                uy = dy + y
                if (ux,uy) not in visited:
                    visited.add((ux,uy))
                    if ux == m-1 and uy == n-1:
                        ans = max(ans,grid[ux][uy])
                        return ans
                    if isValid(ux,uy) and (grid[ux][uy],(ux,uy)) not in heap:
                        heapq.heappush(heap,(grid[ux][uy],(ux,uy)))
                
            min_elem = heapq.heappop(heap)
            ans = max(ans,min_elem[0])
            return explore(min_elem[1][0],min_elem[1][1])
            
        ans =explore(0,0)

        return ans
from functools import lru_cache
from collections import defaultdict
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = defaultdict(list)
        for s,d,cost in flights:
            graph[s].append((d,cost))
        @lru_cache(None)
        def travel(src,k):
            if src == dst:
                return 0
            if k <= 0:
                return float('inf')
            cost1 = float('inf')
            for d in graph[src]:
                #choose
                cost1 = min(cost1,d[1] + travel(d[0],k-1))
                
            return cost1
        ans =  travel(src,k+1)
        return ans if ans != float('inf') else -1
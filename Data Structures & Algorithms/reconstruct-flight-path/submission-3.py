from collections import defaultdict, Counter

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)
        for from_, to_ in sorted(tickets, reverse=True):
            graph[from_].append(to_)
        ans = []
        def dfs(from_):
            while graph[from_]:
                dfs(graph[from_].pop())
            ans.append(from_)
        dfs('JFK')
        return ans[::-1]
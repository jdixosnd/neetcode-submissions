from collections import defaultdict
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = defaultdict(list)
        for n1,n2 in edges:
            graph[n1].append(n2)
            graph[n2].append(n1)
        seen = set()
        def dfs(node):
            
            seen.add(node)
            for n in graph[node]:
                if n not in seen:
                    dfs(n)
        totalComponents = 0
        for node in range(n):
            if node not in seen:
                totalComponents+=1
                dfs(node)
        return totalComponents


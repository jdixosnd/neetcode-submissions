from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False
        
        data = defaultdict(list)
        for edge in edges:
            data[edge[0]].append(edge[1])
            data[edge[1]].append(edge[0])
        
        visited = set()
        def dfs(node):
            visited.add(node)
            for n in data[node]:
                if n not in visited:
                    dfs(n)
        dfs(0)
        return len(visited) == n
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent =[i for i in range(n+1)]
        def find(node):
            nonlocal parent
            if parent[node] != node:
                parent[node] = find(parent[node])
            return parent[node]
        def union(a,b):
            root_a = find(a)
            root_b = find(b)
            if root_a == root_b:
                return False
            parent[root_a] = root_b
            return True
        
        for n1,n2 in edges:
            if not union(n1,n2):
                return [n1,n2]
        return [-1,-1]
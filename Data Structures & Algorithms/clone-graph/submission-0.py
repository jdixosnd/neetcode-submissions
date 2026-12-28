"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        def dfs(node, neighbors):
            for n in neighbors:
                
                if visited[n.val] == None:
                    visited[n.val] = Node(val = n.val)
                    dfs(visited[n.val],n.neighbors) 
                node.neighbors.append(visited[n.val])

                
        visited = [None]*101
        visited[node.val] = Node(val = node.val)
        dfs(visited[node.val], node.neighbors)
        return visited[node.val]

"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""
from collections import defaultdict
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        map = defaultdict()
        map[None] = None
        node= head
        while node:
            map[node] = Node(x = node.val)
            node = node.next
        
        node = head
        while node:
            map[node].next = map[node.next]
            map[node].random = map[node.random]
            node = node.next
        return map[head]
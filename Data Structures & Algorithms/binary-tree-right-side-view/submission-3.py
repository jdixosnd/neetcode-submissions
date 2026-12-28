# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        queue = deque([root])
        vals = []
        while queue:
            no_of_nodes = len(queue)
            for _ in range(no_of_nodes):
                node = queue.popleft()
                lastNode = node

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            vals.append(lastNode.val)
        return vals
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        queue = deque([(root,float('-inf'),float('inf'))])
        while queue:
            no_of_elems = len(queue)
            for _ in range(no_of_elems):
                node,left,right = queue.popleft()
            
                if left >= node.val or right <= node.val: 
                    return False

                if node.left:
                    queue.append((node.left,left,node.val))
                if node.right:
                    queue.append((node.right,node.val,right))
        return True
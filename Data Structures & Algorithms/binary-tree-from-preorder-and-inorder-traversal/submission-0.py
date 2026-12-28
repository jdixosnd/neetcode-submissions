# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import defaultdict
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_map = defaultdict()
        for ind in range(len(inorder)):
            inorder_map[inorder[ind]] = ind
        
        current_id = 0
        def iterate(left, right):
            nonlocal current_id
            if left > right:
                return

            root_elem = preorder[current_id]
            root = TreeNode(val = root_elem)
            current_id +=1
            mid = inorder_map[root_elem]
            root.left = iterate(left, mid-1)
            root.right = iterate(mid+1, right)
            return root

        return iterate(0, len(preorder)-1)
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        totalGoodNodes = 0
        def dfs(node,maximumNodeVal):
            nonlocal totalGoodNodes
            if not node:
                return
            if node.val >= maximumNodeVal:
                maximumNodeVal=node.val
                totalGoodNodes +=1
            if node.left:
                dfs(node.left,maximumNodeVal)
            if node.right:
                dfs(node.right,maximumNodeVal)
        dfs(root,float('-inf'))
        return totalGoodNodes
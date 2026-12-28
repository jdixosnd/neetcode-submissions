# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(node,target,ancestors):
            if node is None:
                return False
            ancestors.append(node)   
            if node.val == target:
                return True

            if dfs(node.left, target, ancestors) or dfs(node.right, target, ancestors):
                return True
            ancestors.pop()
            return False

        p_nodes =[]
        dfs(root,p.val,p_nodes)
        q_nodes=[]
        dfs(root,q.val,q_nodes)
        
        lca = None
        for p_node, q_node in zip(p_nodes, q_nodes):
            if p_node == q_node:
                lca = p_node
            else:
                break
                
        return lca
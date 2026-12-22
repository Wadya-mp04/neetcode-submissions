# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        LCA = None
        def dfs(root,fq=False,fp=False):
            nonlocal LCA
            if not fp and root == p:
                fp = True
            if not fq and root == q:
                fq = True
            if root.left and not LCA:    
                resp,resq = dfs(root.left)
                fp = fp or resp
                fq = fq or resq
            if root.right and not LCA:
                resp,resq = dfs(root.right)
                fp = fp or resp
                fq = fq or resq
            if fp and fq and not LCA:
                LCA = root

            return fp,fq
        dfs(root)
        return LCA
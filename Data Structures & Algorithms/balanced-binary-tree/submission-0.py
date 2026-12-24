# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True
        def dfs(root):
            nonlocal balanced
            if not root:
                return 0
            lengthL = 0
            lengthR = 0
            if root.left and balanced:
                lengthL = dfs(root.left) + 1
            if root.right and balanced:
                lengthR = dfs(root.right) + 1
            if abs(lengthL-lengthR) > 1:
                balanced = False
            return max(lengthL,lengthR)
        dfs(root)
        return balanced
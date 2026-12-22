# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # queue = deque([root])
        # if not root:
        #     return 0
        # else:
        #     depth1 = 0
        #     depth2 = 0
        #     while len(queue)>0:
        #         n = len(queue)
        #         newLevel = []
        #         for _ in range(n):
        #             node = queue.popLeft()
        #             if node.left:
        self.maxdiameter = 0
        def dfs(root):
            if not root:
                return 0
            else:
                leftdepth = dfs(root.left) if root.left else 0
                rightdepth = dfs(root.right) if root.right else 0
                self.maxdiameter = max(self.maxdiameter,leftdepth+rightdepth)
                return max(leftdepth,rightdepth)+1
        
        dfs(root)
        return self.maxdiameter
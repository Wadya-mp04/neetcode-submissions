# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (p is not None and q is None) or (p is None and q is not None):
            return False
        same = True
        stackp = deque([p])
        stackq = deque([q])
        while max(len(stackp),len(stackq)):
            nodep,nodeq = stackp.pop(),stackq.pop()
            if (nodep is not None and nodeq is None) or (nodep is None and nodeq is not None):
                same = False
                break
            if nodep is not None and nodeq is not None: 
                if nodep.val != nodeq.val:
                    same = False
                    break
                if nodep.left :
                    stackp.append(nodep.left)
                else:
                    stackp.append(None)
                if nodep.right:
                    stackp.append(nodep.right)
                else:
                    stackp.append(None)
                if nodeq.left :
                    stackq.append(nodeq.left)
                else:
                    stackq.append(None)
                if nodeq.right:
                    stackq.append(nodeq.right)
                else:
                    stackq.append(None)
        return same


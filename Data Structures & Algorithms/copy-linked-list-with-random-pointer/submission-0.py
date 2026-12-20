"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None
        originaltocopy = {}
        curr = head
        newCurr = Node(0)
        while curr:
            newCurr.val = curr.val 
            originaltocopy[curr] = newCurr
            if curr.next:
                newCurr.next = Node(0)
            newCurr = newCurr.next
            curr= curr.next
        curr = head
        newCurr = originaltocopy[curr]
        while newCurr:
            if curr.random is None:
                newCurr.random = None
            else:
                newCurr.random = originaltocopy[curr.random]
            newCurr = newCurr.next
            curr = curr.next
        return originaltocopy[head]



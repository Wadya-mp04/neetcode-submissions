# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        newHead = None
        current = head
        
        while current is not None:
            next_node = current.next
            current.next = newHead
            newHead = current
            current = next_node
            
        return newHead
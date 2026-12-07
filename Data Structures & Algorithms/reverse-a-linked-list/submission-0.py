# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # next = head.next
        current = head
        newHead = head
        if head is None :
            return None
        while current is not None:
            next = current.next
            if current is head:
                current.next = None
            else:
                current.next = newHead
                newHead = current
            current = next
        return newHead
        
        


            
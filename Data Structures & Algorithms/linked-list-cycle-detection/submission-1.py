# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None:
            return False
        slow,fast = head,head.next
        while fast != None:
            if slow == fast:
                return True
            fast = fast.next
            if fast == None:
                return False
            fast = fast.next
            slow = slow.next
        return False
        
        
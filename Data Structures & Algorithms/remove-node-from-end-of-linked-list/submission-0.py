# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        s,f = head,head
        prev = None
        count=1
        while f.next is not None:
            if not (count<n):
                prev = s
                s=s.next
            f = f.next
            count+=1
        if prev is not None:
            prev.next = s.next
            s.next = None
            return head
        else:
            return head.next


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        s,f = head,head
        while f is not None:
            f=f.next
            if f is not None:
                f = f.next
            if f is None:
                break
            s = s.next
        
        secondHead = s.next
        s.next = None
        prev = None
        curr = secondHead
        while curr is not None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        p1 = head
        p2 = prev
        while p2 is not None:
            tmp1 = p1.next
            tmp2 = p2.next
            p1.next = p2
            p2.next = tmp1
            p1 = tmp1
            p2 = tmp2
                  
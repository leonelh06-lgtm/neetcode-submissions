# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        fast = head.next
        slow = head
        while(fast and fast.next):
            slow = slow.next
            fast = fast.next.next

        t2 = slow.next
        prev = slow.next = None
        while(t2):
            tmp = t2.next
            t2.next = prev
            prev = t2
            t2 = tmp

        t1, t2 = head, prev
        while(t2):
            tmp1, tmp2 = t1.next, t2.next
            t1.next = t2
            t2.next = tmp1
            t1, t2 = tmp1, tmp2
        
        

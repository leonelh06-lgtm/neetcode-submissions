# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr, count = head, 0

        prev = None
        length = 0
        while(curr):
            length += 1
            curr = curr.next
        removeIdx = length - n

        #Just remove first value
        curr = head
        if removeIdx == 0:
            return head.next;
        for i in range(length - 1):
            if((i+1) == removeIdx):
                curr.next = curr.next.next
                break
            curr = curr.next
        return head


            
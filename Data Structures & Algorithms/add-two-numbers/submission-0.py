# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = l1
        curr2 = l2
        carry = 0
        prev = None
        while(curr1 and curr2):
            tmp = curr1.val
            curr1.val = (curr1.val + curr2.val + carry) % 10
            carry = (tmp + curr2.val + carry) // 10
            prev = curr1
            curr1 = curr1.next
            curr2 = curr2.next
        while(curr1):
            tmp = curr1.val
            curr1.val = (curr1.val + carry) % 10
            carry = (tmp + carry) // 10
            prev = curr1
            curr1 = curr1.next
        if(curr2):
            prev.next = curr2
        while(curr2):
            tmp = curr2.val
            curr2.val = (curr2.val + carry) % 10
            carry = (tmp + carry) //10
            prev.next = curr2
            prev = curr2
            curr2 = curr2.next
        if(carry > 0):
            prev.next = ListNode(carry)
        return l1;
        

        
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
        if not head:
            return None
        copies = {None:None}
        curr = head
        newHead = Node(curr.val)
        currNewHead = newHead
        while curr:
            copies[curr] = currNewHead
            if curr.next:
                currNewHead.next = Node(curr.next.val)
            curr = curr.next
            currNewHead = currNewHead.next

        curr = head
        currNewHead = newHead
        while curr:
            currNewHead.random = copies[curr.random]
            curr = curr.next
            currNewHead = currNewHead.next
        return newHead
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # recursive

        if head is None:
            return
        
        nxt = head
        if head.next:
            nxt = self.reverseList(head.next)
            head.next.next = head
            head.next = None
        return nxt
        
        # iterative
        cur = head
        prev = None

        while cur: 
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        head = prev
        return head
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        if head is None:
            return
        
        head.next = self.removeElements(head.next, val)
        if head.val == val:
            head = head.next
        return head

        # iterative
        cur = head
        head = ListNode(-1)
        head.next = cur
        cur = head.next
        p = head
        while cur:
            if cur.val == val:
                cur = cur.next
                p.next = cur
            else:
                cur = cur.next
                p = p.next
        return head.next
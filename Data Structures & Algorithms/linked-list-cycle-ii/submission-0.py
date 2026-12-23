# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        f = head
        s = head

        while f and f.next:
            s = s.next
            f = f.next.next
            if f == s:
                break
        if f is None or f.next is None:
            return None
        s0 = head
        while s0 != s:
            s = s.next
            s0 = s0.next
        return s0
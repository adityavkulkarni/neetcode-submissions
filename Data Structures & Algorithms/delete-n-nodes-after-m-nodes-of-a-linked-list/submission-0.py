# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteNodes(self, head: Optional[ListNode], m: int, n: int) -> Optional[ListNode]:
        cur = head

        moves = 0
        removed = 0
        p = None
        while cur:
            if moves == m:
                while removed < n:
                    if not cur.next:
                        p.next = None
                        return head
                    cur = cur.next
                    removed += 1
                p.next = cur
                moves = 0
                removed = 0
            p = cur
            cur = cur.next
            moves += 1
        return head

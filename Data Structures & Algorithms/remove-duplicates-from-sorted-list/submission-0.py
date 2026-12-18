# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        seen = set()
        dummy = ListNode(-1)
        dummy.next = head
        cur = dummy.next
        prev = dummy
        while cur:
            if cur.val in seen:
                prev.next = cur.next
                cur = cur.next
            else:
                seen.add(cur.val)
                cur=cur.next
                prev = prev.next
        return dummy.next
        
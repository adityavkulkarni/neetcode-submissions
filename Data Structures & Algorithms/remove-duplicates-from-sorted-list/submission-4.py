# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #iterative
        cur = head
        while cur:
            while cur.next and cur.val == cur.next.val:
                cur.next = cur.next.next
            cur = cur.next
        return head

        # recursive
        if head is None: 
            return None
        
        head.next = self.deleteDuplicates(head.next)

        if head.next and head.val == head.next.val:
            head = head.next
        return head


        # hashset
        seen = set()
        dummy = ListNode(-1)
        dummy.next = head
        cur = dummy.next
        prev = dummy
        while cur:
            if cur.val in seen:
                prev.next = cur.next
            else:
                seen.add(cur.val)
                prev = prev.next
            cur=cur.next
        return dummy.next
        
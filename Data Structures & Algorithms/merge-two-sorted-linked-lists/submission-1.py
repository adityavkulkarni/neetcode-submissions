# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None: return list2
        if list2 is  None: return list1

        c1 = list1
        c2 = list2
        head = ListNode(-1)
        cur = head

        while c1 and c2:
            if c1.val <= c2.val:
                nxt = c1.next
                c1.next = None
                cur.next = c1
                c1 = nxt
            else:
                nxt = c2.next
                c2.next = None
                cur.next = c2
                c2 = nxt
            cur = cur.next

        while c1: 
            nxt = c1.next
            c1.next = None
            cur.next = c1
            c1 = nxt
            cur = cur.next
        while c2: 
            nxt = c2.next
            c2.next = None
            cur.next = c2
            c2 = nxt
            cur = cur.next
        return head.next
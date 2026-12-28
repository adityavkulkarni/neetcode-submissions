# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # recursive
        head = ListNode(-1)

        def rec(l1, l2, cur):
            if l1 is None:
                return l2
            if l2 is None:
                return l1
            if l1.val < l2.val:
                cur.next = l1
                nxt = l1.next
                l1.next = None
                l1 = nxt
            else:
                cur.next = l2
                nxt = l2.next
                l2.next = None
                l2 = nxt
            cur = cur.next
            cur.next = rec(l1, l2, cur)
            return cur
        return rec(list1, list2, head)

        # iterative
        head = ListNode(-1)
        cur = head
        while list1 and list2:
            if list1.val < list2.val:
                cur.next = list1
                nxt = list1.next
                list1.next = None
                list1 = nxt
            else:
                cur.next = list2
                nxt = list2.next
                list2.next = None
                list2 = nxt
            cur = cur.next
        

        while list1:
            cur.next = list1
            nxt = list1.next
            list1.next = None
            list1 = nxt
            cur = cur.next
        
        while list2:
            cur.next = list2
            nxt = list2.next
            list2.next = None
            list2 = nxt
            cur = cur.next
        return head.next
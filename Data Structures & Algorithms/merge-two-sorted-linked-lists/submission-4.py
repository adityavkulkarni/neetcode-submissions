# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # recursive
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
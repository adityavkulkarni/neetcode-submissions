# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        l1 = list1
        l2 = list2
        head = ListNode()
        if l1 is None:
            return l2
        elif l2 is None: 
            return l1
        if l1.val < l2.val:
            head.val = l1.val
            l1 = l1.next
        else: 
            head.val = l2.val
            l2 = l2.next
        prev = head
        while l1 is not None and l2 is not None:
            if l1.val < l2.val:
                cur = ListNode()
                cur.val = l1.val
                l1 = l1.next
            else: 
                cur = ListNode()
                cur.val = l2.val
                l2 = l2.next
            prev.next = cur
            prev = prev.next
        
        if l1 is None and l2 is not None:
            prev.next = l2
        elif l1 is not None and l2 is None:
            prev.next = l1
        return head
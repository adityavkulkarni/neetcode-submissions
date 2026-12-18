# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeInBetween(self, list1: Optional[ListNode], a: int, b: int, list2: Optional[ListNode]) -> Optional[ListNode]:
        l2_start = list2
        l2_end = list2
        while l2_end.next is not None:
            l2_end = l2_end.next
        dummy = ListNode(-1)
        dummy.next = list1
        
        na = dummy
        nb = list1


        while a and na: 
            na = na.next
            a -= 1

        while b and nb: 
            nb = nb.next
            b -= 1
        na.next = l2_start
        l2_end.next = nb.next
        return list1
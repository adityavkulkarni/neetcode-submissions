# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:

    def reverse(self, h):
        c = h
        p = None
        while c:
            n = c.next
            c.next = p
            p = c
            c = n
        return p

    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        slow = head
        fast = head
        p = None
        while fast and fast.next:
            p = slow
            slow = slow.next
            fast = fast.next.next
        
        if fast:
            slow = slow.next
        
        nh = self.reverse(slow)
        
        while nh and head:
            if nh.val != head.val:
                return False
            nh = nh.next
            head = head.next
        return True

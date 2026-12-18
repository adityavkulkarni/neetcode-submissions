# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def plusOne(self, head: ListNode) -> ListNode:
        
        def reverse(c):
            if c is None: return None
            nxt = c
            if c.next:
                nxt = reverse(c.next)
                c.next.next = c
                c.next = None
            return nxt
        
        head = reverse(head)
        carry = True

        c = head
        while c and carry:
            if c.val < 9:
                c.val += 1
                carry = False
                break
            else:
                c.val = 0
            c = c.next

        c = head
        while carry and c.next is None:
            c.next = ListNode(1)
            c = c.next
            carry = False

        return reverse(head)
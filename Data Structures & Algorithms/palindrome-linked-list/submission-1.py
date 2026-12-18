# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        stack = []

        cur = head
        while cur:
            stack.append(cur)
            cur = cur.next

        l = len(stack)
        if l % 2: stack.pop(l // 2)
        cur = head
        while cur and cur.val != stack.pop().val:
            cur = cur.next
        return cur is not None
        
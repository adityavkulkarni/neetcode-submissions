# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        s = head
        f = head

        while f and f.next:
            s = s.next
            f = f.next.next
        
        stack = []
        while s:
            stack.append(s)
            s = s.next
        
        n = head
        mts = 0
        while stack:
            mts = max(mts, n.val + stack.pop().val)
            n = n.next
        return mts
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        tail = head
        stack = []
        while tail:
            stack.append(tail)
            tail = tail.next
        
        cur = head
        for i in range(len(stack)//2):
            nxt = cur.next
            last = stack.pop()
            last.next = nxt
            cur.next = last
            cur = nxt
        cur.next = None

